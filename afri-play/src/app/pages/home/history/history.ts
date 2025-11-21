import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { NavbarComponent } from '../navbar/navbar';

@Component({
  selector: 'app-history',
  imports: [NavbarComponent, RouterLink],
  templateUrl: './history.html',
  styleUrl: './history.css',
})
export class HistoryComponent {

}
