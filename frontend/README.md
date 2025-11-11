# University Management Platform - Frontend

Modern, responsive frontend built with SvelteKit and TypeScript.

## 🚀 Features

- **Authentication**: JWT-based login with role-based access control
- **Dashboard**: Statistics and quick actions
- **CRUD Operations**: Manage all university entities
- **CSV Import/Export**: Bulk student and teacher management
- **Schedule Management**: Calendar view with conflict detection
- **Absence Tracking**: Record and justify student absences
- **Messaging System**: Communication between users
- **Responsive Design**: Works on desktop and mobile devices

## 🛠️ Tech Stack

- **SvelteKit**: Modern web framework
- **TypeScript**: Type-safe development
- **Axios**: HTTP client for API calls
- **Vite**: Fast build tool
- **Docker**: Containerization

## 📋 Prerequisites

- Node.js 20+
- Docker & Docker Compose
- Backend API running

## 🏃‍♂️ Quick Start

### With Docker (Recommended)

```bash
# Start all services (db, backend, frontend)
docker-compose up -d

# View logs
docker-compose logs -f frontend

# Access the app
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Local Development

```bash
# Install dependencies
cd frontend
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## 🔐 Default Login

```
Login: admin
Password: Admin123!
```

## 📁 Project Structure

```
frontend/
├── src/
│   ├── lib/
│   │   ├── api.ts              # API client
│   │   ├── stores/
│   │   │   └── auth.ts         # Authentication store
│   │   ├── components/
│   │   │   ├── Header.svelte
│   │   │   ├── Sidebar.svelte
│   │   │   ├── Modal.svelte
│   │   │   └── StatCard.svelte
│   │   ├── constants.ts        # App constants
│   │   └── utils.ts            # Utility functions
│   ├── routes/
│   │   ├── +layout.svelte      # Root layout
│   │   ├── login/              # Login page
│   │   └── dashboard/          # Dashboard pages
│   │       ├── +layout.svelte  # Dashboard layout
│   │       ├── +page.svelte    # Dashboard home
│   │       ├── departments/    # Departments management
│   │       ├── students/       # Students management
│   │       ├── teachers/       # Teachers management
│   │       ├── schedules/      # Schedule management
│   │       ├── absences/       # Absence tracking
│   │       └── messages/       # Messaging
│   ├── app.html                # HTML template
│   └── app.css                 # Global styles
├── package.json
├── svelte.config.js
├── vite.config.ts
├── tsconfig.json
├── Dockerfile
└── .env
```

## 🎨 Key Components

### Authentication Store (`src/lib/stores/auth.ts`)

Manages user authentication state:
- Login/Logout
- JWT token management
- User session persistence
- Protected route access

### API Client (`src/lib/api.ts`)

Centralized API communication:
- Axios interceptors for auth tokens
- Type-safe API methods
- Error handling
- All CRUD operations

### Layout Components

- **Sidebar**: Role-based navigation menu
- **Header**: Top bar with user info and logout
- **Modal**: Reusable modal dialog
- **StatCard**: Dashboard statistics cards

## 🔒 Role-Based Access

### Admin
- Full access to all features
- User management
- Department/Specialty/Level/Group management
- CSV import/export

### Teacher
- View schedules
- Record absences
- View student information
- Send messages

### Student
- View own schedule
- View own absences
- Send messages

### Staff
- Limited administrative access

## 📱 Pages

### Dashboard (`/dashboard`)
- Statistics overview
- Quick action buttons
- Role-based navigation

### Departments (`/dashboard/departments`)
- List all departments
- Create/Edit/Delete departments
- Search and filter

### Students (`/dashboard/students`)
- List all students
- Create/Edit/Delete students
- CSV import/export
- Filter by group/specialty

### Teachers (`/dashboard/teachers`)
- List all teachers
- Create/Edit/Delete teachers
- CSV import/export
- Filter by department

### Schedules (`/dashboard/schedules`)
- Calendar view
- Create/Edit/Delete schedules
- Conflict detection
- Filter by room/teacher/group

### Absences (`/dashboard/absences`)
- List all absences
- Record absences (bulk)
- Justify absences
- Filter by student/date

### Messages (`/dashboard/messages`)
- Inbox
- Conversations
- Send messages
- User search

## 🔧 Configuration

### Environment Variables

Create a `.env` file:

```env
PUBLIC_API_URL=http://localhost:8000
VITE_API_URL=http://localhost:8000
PUBLIC_APP_NAME=University Management Platform
PUBLIC_APP_VERSION=1.0.0
```

### API Proxy

Vite is configured to proxy API requests in development:

```typescript
// vite.config.ts
server: {
  proxy: {
    '/api': {
      target: 'http://backend:8000',
      changeOrigin: true
    }
  }
}
```

## 🎨 Styling

Global styles are in `src/app.css`:
- CSS variables for theming
- Utility classes (btn, card, form, table, etc.)
- Responsive design
- Dark/Light mode support

### CSS Variables

```css
--primary: #2563eb
--success: #10b981
--danger: #ef4444
--warning: #f59e0b
--info: #3b82f6
```

## 🧪 Development

### Adding a New Page

1. Create route folder: `src/routes/dashboard/newpage/`
2. Add `+page.svelte` file
3. Add route to Sidebar menu
4. Implement CRUD operations using API client

### Creating a Component

```svelte
<script lang="ts">
  export let title: string;
  export let value: number;
</script>

<div class="component">
  <h3>{title}</h3>
  <p>{value}</p>
</div>

<style>
  .component {
    /* Component styles */
  }
</style>
```

## 📦 Building for Production

```bash
# Build the app
npm run build

# The build output will be in the `build` directory
# Deploy using the built-in Node adapter
node build
```

### Docker Production Build

```bash
# Build production image
docker build -t university-frontend .

# Run container
docker run -p 5173:5173 university-frontend
```

## 🐛 Troubleshooting

### API Connection Issues

1. Check backend is running: `docker-compose ps`
2. Verify API URL in `.env`
3. Check CORS settings in backend
4. View browser console for errors

### Authentication Issues

1. Clear localStorage: `localStorage.clear()`
2. Check token expiry (24 hours default)
3. Verify credentials with backend
4. Check network requests in DevTools

### Build Errors

```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear SvelteKit cache
rm -rf .svelte-kit
npm run dev
```

## 📚 Resources

- [SvelteKit Documentation](https://kit.svelte.dev/)
- [Svelte Documentation](https://svelte.dev/)
- [TypeScript Documentation](https://www.typescriptlang.org/)
- [Vite Documentation](https://vitejs.dev/)

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## 📝 License

This project is part of the University Management Platform.

---

**Happy Coding! 🎓**
