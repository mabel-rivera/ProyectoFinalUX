import { Component, OnInit, CUSTOM_ELEMENTS_SCHEMA } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, NavigationEnd, RouterLink, RouterModule } from '@angular/router';


@Component({
  selector: 'app-navbar',
  standalone: true,
  imports: [RouterLink, CommonModule, RouterModule],
  templateUrl: './navbar.html',
  styleUrls: ['./navbar.css'],
  schemas: [CUSTOM_ELEMENTS_SCHEMA]
})

export class NavbarComponent implements OnInit {
  userName: string = 'User';   
  menuResponsive = false;

  constructor(private router: Router) { }

  ngOnInit(): void {
    this.userName = localStorage.getItem('userName') || 'User';
  }

  menuOpen = false;
  showExitModal = false;
  name = " ";   

  toggleMenu() {
    this.menuOpen = !this.menuOpen;
  }

  openExitModal() {
    this.menuOpen = false;
    this.showExitModal = true;
  }

  confirmLogout() {
    localStorage.clear();
    this.showExitModal = false;
    this.router.navigate(['/login']);
  }
cancelLogout() {
  this.showExitModal = false;
}
}
