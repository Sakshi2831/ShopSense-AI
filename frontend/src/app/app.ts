
import {
  Component,
  inject,
  signal,
  computed,
  OnInit
} from '@angular/core';

import { FormsModule } from '@angular/forms';
import { DecimalPipe } from '@angular/common';
import { Subscription } from 'rxjs';

import {
  Api,
  Product,
  ProductComparisonResponse
} from './services/api';

@Component({
  selector: 'app-root',
  imports: [FormsModule, DecimalPipe],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App implements OnInit {

  private api = inject(Api);

  // Backend status
  backendStatus = signal('Connecting...');
  backendVersion = signal('');

  // Search
  searchQuery = '';
  products = signal<Product[]>([]);

  // Search status
  loading = signal(false);
  errorMessage = signal('');
  hasSearched = signal(false);

  // Product filters
  minPrice = signal<number | null>(null);
  maxPrice = signal<number | null>(null);

  selectedPlatform = signal('all');
  sortBy = signal('relevance');

  // Price comparison state
  selectedProduct = signal<Product | null>(null);

  comparisonResult =
    signal<ProductComparisonResponse | null>(null);

  comparisonLoading = signal(false);
  comparisonError = signal('');
  showComparison = signal(false);

  private comparisonSubscription?: Subscription;

  // Extract available shopping platforms
  platforms = computed(() => {

    return [...new Set(
      this.products()
        .map(product => product.source)
        .filter((source): source is string => !!source)
    )].sort();

  });

  // Filter and sort products
  filteredProducts = computed(() => {

    let result = [...this.products()];

    const min = this.minPrice();
    const max = this.maxPrice();
    const platform = this.selectedPlatform();
    const sort = this.sortBy();

    // Minimum price filter
    if (min !== null) {

      result = result.filter(product =>
        typeof product.extracted_price === 'number' &&
        product.extracted_price >= min
      );

    }

    // Maximum price filter
    if (max !== null) {

      result = result.filter(product =>
        typeof product.extracted_price === 'number' &&
        product.extracted_price <= max
      );

    }

    // Shopping platform filter
    if (platform !== 'all') {

      result = result.filter(product =>
        product.source === platform
      );

    }

    // Price sorting
    if (sort === 'low' || sort === 'high') {

      result.sort((a, b) => {

        const priceA = a.extracted_price;
        const priceB = b.extracted_price;

        if (typeof priceA !== 'number') {
          return typeof priceB !== 'number' ? 0 : 1;
        }

        if (typeof priceB !== 'number') {
          return -1;
        }

        return sort === 'low'
          ? priceA - priceB
          : priceB - priceA;

      });

    }

    return result;

  });

  ngOnInit(): void {
    this.checkBackend();
  }

  // Check backend connection
  checkBackend(): void {

    this.backendStatus.set('Connecting...');

    this.api.getHealth().subscribe({

      next: (response) => {

        this.backendStatus.set(response.status);
        this.backendVersion.set(response.version);

      },

      error: () => {

        this.backendStatus.set('Disconnected');
        this.backendVersion.set('');

      }

    });

  }

  // Reset all product filters
  resetFilters(): void {

    this.minPrice.set(null);
    this.maxPrice.set(null);
    this.selectedPlatform.set('all');
    this.sortBy.set('relevance');

  }

  // Search products
  searchProducts(): void {

    const query = this.searchQuery.trim();

    if (this.loading()) {
      return;
    }

    if (query.length < 2) {

      this.errorMessage.set(
        'Please enter a valid product name.'
      );

      return;

    }

    this.closeComparison();
    this.resetFilters();

    this.loading.set(true);
    this.errorMessage.set('');
    this.products.set([]);
    this.hasSearched.set(true);

    this.api.searchProducts(query, 10).subscribe({

      next: (response) => {

        this.products.set(response.products);
        this.loading.set(false);

      },

      error: (error) => {

        console.error('Product search error:', error);

        this.errorMessage.set(
          'Unable to fetch products. Please try again.'
        );

        this.loading.set(false);

      }

    });

  }

  // Compare prices across shopping platforms
  comparePrices(product: Product): void {

    if (this.comparisonLoading()) {
      return;
    }

    this.selectedProduct.set(product);
    this.comparisonResult.set(null);
    this.comparisonError.set('');
    this.comparisonLoading.set(true);
    this.showComparison.set(true);

    this.comparisonSubscription =
      this.api.compareProducts(product, 20).subscribe({

        next: (response) => {

          this.comparisonResult.set(response);
          this.comparisonLoading.set(false);

        },

        error: (error) => {

          console.error('Comparison error:', error);

          this.comparisonError.set(
            'Unable to compare prices. Please try again.'
          );

          this.comparisonLoading.set(false);

        }

      });

  }

  // Close comparison panel
  closeComparison(): void {

    this.comparisonSubscription?.unsubscribe();

    this.showComparison.set(false);
    this.selectedProduct.set(null);
    this.comparisonResult.set(null);
    this.comparisonError.set('');
    this.comparisonLoading.set(false);

  }

}
