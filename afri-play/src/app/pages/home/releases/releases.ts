import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { NavbarComponent } from '../navbar/navbar';

@Component({
  selector: 'app-releases',
  imports: [NavbarComponent, RouterLink],
  templateUrl: './releases.html',
  styleUrl: './releases.css',
})
export class ReleasesComponent {

}
