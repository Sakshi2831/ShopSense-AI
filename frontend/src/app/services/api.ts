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
}