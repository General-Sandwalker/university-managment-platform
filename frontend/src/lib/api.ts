import axios, { type AxiosInstance, type AxiosError } from 'axios';
import { browser } from '$app/environment';
import { goto } from '$app/navigation';

const API_BASE_URL = browser ? window.location.origin : 'http://backend:8000';

class ApiClient {
	private client: AxiosInstance;

	constructor() {
		this.client = axios.create({
			baseURL: API_BASE_URL,
			headers: {
				'Content-Type': 'application/json'
			}
		});

		// Request interceptor to add auth token
		this.client.interceptors.request.use(
			(config) => {
				if (browser) {
					const token = localStorage.getItem('access_token');
					if (token) {
						config.headers.Authorization = `Bearer ${token}`;
					}
				}
				return config;
			},
			(error) => Promise.reject(error)
		);

		// Response interceptor to handle errors
		this.client.interceptors.response.use(
			(response) => response,
			(error: AxiosError) => {
				if (error.response?.status === 401 && browser) {
					localStorage.removeItem('access_token');
					localStorage.removeItem('user');
					goto('/login');
				}
				return Promise.reject(error);
			}
		);
	}

	// Auth
	async login(login: string, password: string) {
		const response = await this.client.post('/api/auth/login', {
			login,
			password
		});
		return response.data;
	}

	async getCurrentUser() {
		const response = await this.client.get('/api/auth/me');
		return response.data;
	}

	async changePassword(oldPassword: string, newPassword: string) {
		const response = await this.client.post('/api/auth/change-password', {
			old_password: oldPassword,
			new_password: newPassword
		});
		return response.data;
	}

	// Generic CRUD operations
	async getAll(endpoint: string, params?: any) {
		const response = await this.client.get(`/api/${endpoint}`, { params });
		return response.data;
	}

	async getById(endpoint: string, id: string) {
		const response = await this.client.get(`/api/${endpoint}/${id}`);
		return response.data;
	}

	async create(endpoint: string, data: any) {
		const response = await this.client.post(`/api/${endpoint}`, data);
		return response.data;
	}

	async update(endpoint: string, id: string, data: any) {
		const response = await this.client.put(`/api/${endpoint}/${id}`, data);
		return response.data;
	}

	async delete(endpoint: string, id: string) {
		const response = await this.client.delete(`/api/${endpoint}/${id}`);
		return response.data;
	}

	// Departments
	async getDepartments(params?: any) {
		return this.getAll('departments', params);
	}

	async getDepartment(id: string) {
		return this.getById('departments', id);
	}

	async createDepartment(data: any) {
		return this.create('departments', data);
	}

	async updateDepartment(id: string, data: any) {
		return this.update('departments', id, data);
	}

	async deleteDepartment(id: string) {
		return this.delete('departments', id);
	}

	// Specialties
	async getSpecialties(params?: any) {
		return this.getAll('specialties', params);
	}

	async getSpecialty(id: string) {
		return this.getById('specialties', id);
	}

	async createSpecialty(data: any) {
		return this.create('specialties', data);
	}

	async updateSpecialty(id: string, data: any) {
		return this.update('specialties', id, data);
	}

	async deleteSpecialty(id: string) {
		return this.delete('specialties', id);
	}

	// Levels
	async getLevels(params?: any) {
		return this.getAll('levels', params);
	}

	async getLevel(id: string) {
		return this.getById('levels', id);
	}

	async createLevel(data: any) {
		return this.create('levels', data);
	}

	async updateLevel(id: string, data: any) {
		return this.update('levels', id, data);
	}

	async deleteLevel(id: string) {
		return this.delete('levels', id);
	}

	// Groups
	async getGroups(params?: any) {
		return this.getAll('groups', params);
	}

	async getGroup(id: string) {
		return this.getById('groups', id);
	}

	async createGroup(data: any) {
		return this.create('groups', data);
	}

	async updateGroup(id: string, data: any) {
		return this.update('groups', id, data);
	}

	async deleteGroup(id: string) {
		return this.delete('groups', id);
	}

	// Students
	async getStudents(params?: any) {
		return this.getAll('students', params);
	}

	async getStudent(id: string) {
		return this.getById('students', id);
	}

	async createStudent(data: any) {
		return this.create('students', data);
	}

	async updateStudent(id: string, data: any) {
		return this.update('students', id, data);
	}

	async deleteStudent(id: string) {
		return this.delete('students', id);
	}

	// Teachers
	async getTeachers(params?: any) {
		return this.getAll('teachers', params);
	}

	async getTeacher(id: string) {
		return this.getById('teachers', id);
	}

	async createTeacher(data: any) {
		return this.create('teachers', data);
	}

	async updateTeacher(id: string, data: any) {
		return this.update('teachers', id, data);
	}

	async deleteTeacher(id: string) {
		return this.delete('teachers', id);
	}

	// Subjects
	async getSubjects(params?: any) {
		return this.getAll('subjects', params);
	}

	async getSubject(id: string) {
		return this.getById('subjects', id);
	}

	async createSubject(data: any) {
		return this.create('subjects', data);
	}

	async updateSubject(id: string, data: any) {
		return this.update('subjects', id, data);
	}

	async deleteSubject(id: string) {
		return this.delete('subjects', id);
	}

	// Rooms
	async getRooms(params?: any) {
		return this.getAll('rooms', params);
	}

	async getRoom(id: string) {
		return this.getById('rooms', id);
	}

	async createRoom(data: any) {
		return this.create('rooms', data);
	}

	async updateRoom(id: string, data: any) {
		return this.update('rooms', id, data);
	}

	async deleteRoom(id: string) {
		return this.delete('rooms', id);
	}

	// Schedules
	async getSchedules(params?: any) {
		return this.getAll('schedules', params);
	}

	async getSchedule(id: string) {
		return this.getById('schedules', id);
	}

	async createSchedule(data: any) {
		return this.create('schedules', data);
	}

	async updateSchedule(id: string, data: any) {
		return this.update('schedules', id, data);
	}

	async deleteSchedule(id: string) {
		return this.delete('schedules', id);
	}

	async validateSchedule(data: any) {
		const response = await this.client.post('/api/schedules/validate', data);
		return response.data;
	}

	// Absences
	async getAbsences(params?: any) {
		return this.getAll('absences', params);
	}

	async getAbsence(id: string) {
		return this.getById('absences', id);
	}

	async createAbsence(data: any) {
		return this.create('absences', data);
	}

	async updateAbsence(id: string, data: any) {
		return this.update('absences', id, data);
	}

	async deleteAbsence(id: string) {
		return this.delete('absences', id);
	}

	async bulkCreateAbsences(data: any) {
		const response = await this.client.post('/api/absences/bulk', data);
		return response.data;
	}

	// Events
	async getEvents(params?: any) {
		return this.getAll('events', params);
	}

	async getEvent(id: string) {
		return this.getById('events', id);
	}

	async createEvent(data: any) {
		return this.create('events', data);
	}

	async updateEvent(id: string, data: any) {
		return this.update('events', id, data);
	}

	async deleteEvent(id: string) {
		return this.delete('events', id);
	}

	// Messages
	async getMessages(params?: any) {
		return this.getAll('messages', params);
	}

	async sendMessage(data: any) {
		return this.create('messages', data);
	}

	async getConversation(userId: string, params?: any) {
		const response = await this.client.get(`/api/messages/conversations/${userId}`, { params });
		return response.data;
	}

	async deleteMessage(id: string) {
		return this.delete('messages', id);
	}

	// CSV Import/Export
	async importStudentsCSV(file: File) {
		const formData = new FormData();
		formData.append('file', file);
		const response = await this.client.post('/api/csv/import/students', formData, {
			headers: { 'Content-Type': 'multipart/form-data' }
		});
		return response.data;
	}

	async importTeachersCSV(file: File) {
		const formData = new FormData();
		formData.append('file', file);
		const response = await this.client.post('/api/csv/import/teachers', formData, {
			headers: { 'Content-Type': 'multipart/form-data' }
		});
		return response.data;
	}

	async exportStudentsCSV(params?: any) {
		const response = await this.client.get('/api/csv/export/students', {
			params,
			responseType: 'blob'
		});
		return response.data;
	}

	async exportTeachersCSV(params?: any) {
		const response = await this.client.get('/api/csv/export/teachers', {
			params,
			responseType: 'blob'
		});
		return response.data;
	}

	// Users
	async getUsers(params?: any) {
		return this.getAll('users', params);
	}

	async getUser(id: string) {
		return this.getById('users', id);
	}

	async createUser(data: any) {
		return this.create('users', data);
	}

	async updateUser(id: string, data: any) {
		return this.update('users', id, data);
	}

	async deleteUser(id: string) {
		return this.delete('users', id);
	}
}

export const api = new ApiClient();
