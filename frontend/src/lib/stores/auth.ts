import { writable } from 'svelte/store';
import { browser } from '$app/environment';
import { goto } from '$app/navigation';
import { api } from '$lib/api';

export interface User {
	id: string;
	login: string;
	email: string;
	nom?: string;
	prenom?: string;
	role: 'admin' | 'teacher' | 'student' | 'staff';
	created_at: string;
	updated_at: string;
}

interface AuthState {
	user: User | null;
	token: string | null;
	isAuthenticated: boolean;
	isLoading: boolean;
}

function createAuthStore() {
	const { subscribe, set, update } = writable<AuthState>({
		user: null,
		token: null,
		isAuthenticated: false,
		isLoading: true
	});

	return {
		subscribe,
		
		init: async () => {
			if (!browser) return;
			
			const token = localStorage.getItem('access_token');
			const userStr = localStorage.getItem('user');
			
			if (token && userStr) {
				try {
					const user = JSON.parse(userStr);
					// Verify token is still valid
					const currentUser = await api.getCurrentUser();
					set({
						user: currentUser,
						token,
						isAuthenticated: true,
						isLoading: false
					});
				} catch (error) {
					// Token expired or invalid
					localStorage.removeItem('access_token');
					localStorage.removeItem('user');
					set({
						user: null,
						token: null,
						isAuthenticated: false,
						isLoading: false
					});
				}
			} else {
				set({
					user: null,
					token: null,
					isAuthenticated: false,
					isLoading: false
				});
			}
		},
		
		login: async (login: string, password: string) => {
			try {
				const response = await api.login(login, password);
				const token = response.access_token;
				
				// Store token
				if (browser) {
					localStorage.setItem('access_token', token);
				}
				
				// Get user info
				const user = await api.getCurrentUser();
				
				// Store user
				if (browser) {
					localStorage.setItem('user', JSON.stringify(user));
				}
				
				set({
					user,
					token,
					isAuthenticated: true,
					isLoading: false
				});
				
				// Redirect to dashboard
				goto('/dashboard');
				
				return { success: true };
			} catch (error: any) {
				return { 
					success: false, 
					error: error.response?.data?.detail || 'Login failed' 
				};
			}
		},
		
		logout: () => {
			if (browser) {
				localStorage.removeItem('access_token');
				localStorage.removeItem('user');
			}
			
			set({
				user: null,
				token: null,
				isAuthenticated: false,
				isLoading: false
			});
			
			goto('/login');
		},
		
		updateUser: (user: User) => {
			if (browser) {
				localStorage.setItem('user', JSON.stringify(user));
			}
			update(state => ({
				...state,
				user
			}));
		}
	};
}

export const authStore = createAuthStore();
