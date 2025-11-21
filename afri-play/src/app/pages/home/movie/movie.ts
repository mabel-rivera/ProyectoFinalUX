import { Component, CUSTOM_ELEMENTS_SCHEMA } from '@angular/core';
import { RouterLink } from '@angular/router';
import { NavbarComponent } from '../navbar/navbar';

@Component({
  selector: 'app-movie',
  standalone: true,
  imports: [ NavbarComponent, RouterLink ],
  templateUrl: './movie.html',
  styleUrl: './movie.css',
  schemas: [CUSTOM_ELEMENTS_SCHEMA] 
})
export class MovieComponent {

}
