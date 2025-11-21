import { Component, CUSTOM_ELEMENTS_SCHEMA } from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { AuthService } from '../../services/auth.service';

@Component({
  selector: 'app-signup',
  standalone: true,
  imports: [FormsModule, CommonModule],
  templateUrl: './signup.html',
  styleUrls: ['./signup.css'],
  schemas: [CUSTOM_ELEMENTS_SCHEMA]
})
export class SignupComponent {
  name: string = '';
  email: string = '';
  password: string = '';
  confPassword: string = '';
  error: string = '';
  successMessage: string = ''; 
  showPassword: boolean = false;
  showConfPassword: boolean = false;

  togglePassword() {
    this.showPassword = !this.showPassword;
  }

  toggleConfPassword() {
    this.showConfPassword = !this.showConfPassword;
  }

  constructor(private auth: AuthService, private router: Router) { }

  validateName(name: string): boolean {
    return /^[a-zA-Z\s]+$/.test(name);
  }

  validateEmail(email: string): boolean {
    return /^[a-zA-Z0-9]+@[a-zA-Z]+\.[a-zA-Z]+(\.[a-zA-Z]+)?$/.test(email);
  }

  validatePassword(password: string): boolean {
    return password.length >= 5 && password.length <= 10;
  }
  goToLogin() {
    this.router.navigate(['/login']);
  }
  onSignup(): void {
    this.error = '';
    this.successMessage = ''; // Limpiar mensaje

    if (!this.name || !this.email || !this.password || !this.confPassword) {
      this.error = 'Please fill in all fields';
      return;
    }

    if (!this.validateName(this.name)) {
      this.error = 'Name must contain only letters';
      return;
    }

    if (!this.validateEmail(this.email)) {
      this.error = 'Invalid email format';
      return;
    }

    if (!this.validatePassword(this.password)) {
      this.error = 'Password must be between 5 and 10 characters';
      return;
    }

    if (this.password !== this.confPassword) {
      this.error = 'Passwords do not match';
      return;
    }

    this.auth.signup({
      name: this.name,
      email: this.email,
      password: this.password
    }).subscribe({
      next: (response) => {
        this.successMessage = 'Registration successful!'; // ✅ MENSAJE EN PANTALLA

        // Redirigir después de un momento
        setTimeout(() => {
          this.router.navigate(['/login']);
        }, 1500);
      },
      error: (err) => {
        console.error('Registration error:', err);
        if (err.error && err.error.msg) {
          this.error = err.error.msg;
        } else if (err.message) {
          this.error = err.message;
        } else {
          this.error = 'An error occurred during registration. Please try again.';
        }
      }
    });
  }
}
