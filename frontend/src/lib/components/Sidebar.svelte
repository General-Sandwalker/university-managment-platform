<script lang="ts">
	import { page } from '$app/stores';
	import type { User } from '$lib/stores/auth';

	export let user: User;

	interface MenuItem {
		label: string;
		href: string;
		icon: string;
		roles?: string[];
	}

	const menuItems: MenuItem[] = [
		{ label: 'Dashboard', href: '/dashboard', icon: '🏠' },
		{ label: 'Departments', href: '/dashboard/departments', icon: '🏢', roles: ['admin'] },
		{ label: 'Specialties', href: '/dashboard/specialties', icon: '🎓', roles: ['admin'] },
		{ label: 'Levels', href: '/dashboard/levels', icon: '📊', roles: ['admin'] },
		{ label: 'Groups', href: '/dashboard/groups', icon: '👥', roles: ['admin'] },
		{ label: 'Students', href: '/dashboard/students', icon: '🎓' },
		{ label: 'Teachers', href: '/dashboard/teachers', icon: '👨‍🏫' },
		{ label: 'Subjects', href: '/dashboard/subjects', icon: '📚' },
		{ label: 'Rooms', href: '/dashboard/rooms', icon: '🚪', roles: ['admin'] },
		{ label: 'Schedules', href: '/dashboard/schedules', icon: '📅' },
		{ label: 'Absences', href: '/dashboard/absences', icon: '📋' },
		{ label: 'Events', href: '/dashboard/events', icon: '📌' },
		{ label: 'Messages', href: '/dashboard/messages', icon: '💬' }
	];

	function isMenuItemVisible(item: MenuItem): boolean {
		if (!item.roles) return true;
		return item.roles.includes(user.role);
	}

	$: currentPath = $page.url.pathname;
</script>

<aside class="sidebar">
	<div class="sidebar-header">
		<h2>🎓 University</h2>
	</div>

	<nav class="sidebar-nav">
		{#each menuItems as item}
			{#if isMenuItemVisible(item)}
				<a
					href={item.href}
					class="nav-item"
					class:active={currentPath === item.href}
				>
					<span class="nav-icon">{item.icon}</span>
					<span class="nav-label">{item.label}</span>
				</a>
			{/if}
		{/each}
	</nav>

	<div class="sidebar-footer">
		<div class="user-info">
			<div class="user-avatar">{user.login[0].toUpperCase()}</div>
			<div class="user-details">
				<div class="user-name">{user.prenom || user.login}</div>
				<div class="user-role">{user.role}</div>
			</div>
		</div>
	</div>
</aside>

<style>
	.sidebar {
		width: 260px;
		background-color: var(--dark);
		color: white;
		display: flex;
		flex-direction: column;
		height: 100vh;
		position: sticky;
		top: 0;
	}

	.sidebar-header {
		padding: 1.5rem;
		border-bottom: 1px solid rgba(255, 255, 255, 0.1);
	}

	.sidebar-header h2 {
		color: white;
		font-size: 1.25rem;
		margin: 0;
	}

	.sidebar-nav {
		flex: 1;
		padding: 1rem 0;
		overflow-y: auto;
	}

	.nav-item {
		display: flex;
		align-items: center;
		gap: 0.75rem;
		padding: 0.75rem 1.5rem;
		color: rgba(255, 255, 255, 0.7);
		text-decoration: none;
		transition: all 0.2s;
	}

	.nav-item:hover {
		background-color: rgba(255, 255, 255, 0.05);
		color: white;
	}

	.nav-item.active {
		background-color: var(--primary);
		color: white;
	}

	.nav-icon {
		font-size: 1.25rem;
	}

	.nav-label {
		font-size: 0.875rem;
	}

	.sidebar-footer {
		padding: 1rem;
		border-top: 1px solid rgba(255, 255, 255, 0.1);
	}

	.user-info {
		display: flex;
		align-items: center;
		gap: 0.75rem;
	}

	.user-avatar {
		width: 40px;
		height: 40px;
		border-radius: 50%;
		background-color: var(--primary);
		display: flex;
		align-items: center;
		justify-content: center;
		font-weight: 600;
	}

	.user-details {
		flex: 1;
		min-width: 0;
	}

	.user-name {
		font-size: 0.875rem;
		font-weight: 500;
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}

	.user-role {
		font-size: 0.75rem;
		color: rgba(255, 255, 255, 0.6);
		text-transform: capitalize;
	}

	@media (max-width: 768px) {
		.sidebar {
			width: 70px;
		}

		.sidebar-header h2,
		.nav-label,
		.user-details {
			display: none;
		}

		.nav-item {
			justify-content: center;
			padding: 0.75rem;
		}

		.user-info {
			justify-content: center;
		}
	}
</style>
