import { Component, inject, signal, OnInit } from '@angular/core';
import { Api } from './services/api';

@Component({
  selector: 'app-root',
  imports: [],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App implements OnInit {

  private api = inject(Api);

  backendStatus = signal('Connecting...');
  backendVersion = signal('');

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
}