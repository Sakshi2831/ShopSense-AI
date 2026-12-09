import {
  Component,
  inject,
  signal,
  OnInit
} from '@angular/core';

import { FormsModule } from '@angular/forms';
import { Api, Product } from './services/api';

@Component({
  selector: 'app-root',
  imports: [FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App implements OnInit {

  private api = inject(Api);

  backendStatus = signal('Connecting...');
  backendVersion = signal('');

  searchQuery = '';

  products = signal<Product[]>([]);
  loading = signal(false);
  errorMessage = signal('');
  hasSearched = signal(false);

  ngOnInit(): void {
    this.checkBackend();
  }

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

    this.loading.set(true);
    this.errorMessage.set('');
    this.products.set([]);
    this.hasSearched.set(true);

    this.api.searchProducts(query, 10).subscribe({

      next: (response) => {
        this.products.set(response.products);
        this.loading.set(false);
      },

      error: () => {
        this.errorMessage.set(
          'Unable to fetch products. Please try again.'
        );
        this.loading.set(false);
      }

    });
  }
}