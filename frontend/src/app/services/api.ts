import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

interface HealthResponse {
  status: string;
  version: string;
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
}