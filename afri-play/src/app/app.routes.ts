import { Routes } from '@angular/router';
import { LoginComponent } from './pages/login/login';
import { SignupComponent } from './pages/signup/signup';
import { Home } from './pages/home/home';
import { NavbarComponent } from './pages/home/navbar/navbar';
import { MovieComponent } from './pages/home/movie/movie';
import { HistoryComponent } from './pages/home/history/history';
import { FilmsComponent } from './pages/home/films/films';
import { ReleasesComponent } from './pages/home/releases/releases';

export const routes: Routes = [
    { path: '', redirectTo: 'login', pathMatch: 'full' },
    { path: 'login', component: LoginComponent },
    { path: 'signup', component: SignupComponent },
    { path: 'home', component: Home },
    { path: 'navbar', component: NavbarComponent },
    { path: 'movie', component: MovieComponent },
    { path: 'history', component: HistoryComponent },
    { path: 'films', component: FilmsComponent },
    { path: 'releases', component: ReleasesComponent }, 
];


