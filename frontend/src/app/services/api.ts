
import { Injectable, inject } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';

interface HealthResponse {
  status: string;
  version: string;
}

export interface Product {
  product_id: string | null;
  title: string;
  price: string | null;
  extracted_price: number | null;
  source: string | null;
  rating: number | null;
  reviews: number | null;
  thumbnail: string | null;
  product_link: string | null;
  delivery: string | null;
}

export interface ProductSearchResponse {
  query: string;
  total_results: number;
  products: Product[];
}

// Product comparison request
export interface ProductComparisonRequest {
  selected_product: Product;
  limit: number;
}

// Individual comparison result
export interface ComparedProduct extends Product {
  similarity_score: number;
  classification: string;
  attribute_conflicts: string[];
  savings: number | null;
  savings_percentage: number | null;
}

// Complete comparison response
export interface ProductComparisonResponse {
  selected_product: Product;
  same_products: ComparedProduct[];
  different_variants: ComparedProduct[];
  similar_products: ComparedProduct[];
  best_deal: ComparedProduct | null;
}

@Injectable({
  providedIn: 'root'
})
export class Api {

  private http = inject(HttpClient);

  private baseUrl = 'http://127.0.0.1:8000';

  getHealth(): Observable<HealthResponse> {

    return this.http.get<HealthResponse>(
      `${this.baseUrl}/api/health`
    );

  }

  searchProducts(
    query: string,
    limit: number = 10
  ): Observable<ProductSearchResponse> {

    const params = new HttpParams()
      .set('q', query)
      .set('limit', limit);

    return this.http.get<ProductSearchResponse>(
      `${this.baseUrl}/api/products/search`,
      { params }
    );

  }

  // Compare selected product with live listings
  compareProducts(
    product: Product,
    limit: number = 20
  ): Observable<ProductComparisonResponse> {

    const body: ProductComparisonRequest = {
      selected_product: product,
      limit: limit
    };

    return this.http.post<ProductComparisonResponse>(
      `${this.baseUrl}/api/products/compare`,
      body
    );

  }

}
