<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$lib/api';
	import { authStore, type User } from '$lib/stores/auth';
	import StatCard from '$lib/components/StatCard.svelte';

	let user: User | null = null;
	let loading = true;
	let stats = {
		students: 0,
		teachers: 0,
		departments: 0,
		schedules: 0
	};

	authStore.subscribe((state) => {
		user = state.user;
	});

	onMount(async () => {
		try {
			const [students, teachers, departments, schedules] = await Promise.all([
				api.getStudents({ limit: 1 }),
				api.getTeachers({ limit: 1 }),
				api.getDepartments({ limit: 1 }),
				api.getSchedules({ limit: 1 })
			]);

			stats = {
				students: students.total || 0,
				teachers: teachers.total || 0,
				departments: departments.total || 0,
				schedules: schedules.total || 0
			};
		} catch (error) {
			console.error('Failed to load stats:', error);
		} finally {
			loading = false;
		}
	});
</script>

<svelte:head>
	<title>Dashboard - University Management</title>
</svelte:head>

<div class="dashboard">
	<div class="page-header">
		<h1>Welcome back, {user?.prenom || user?.login}!</h1>
		<p>Here's what's happening in your university today</p>
	</div>

	{#if loading}
		<div class="loading">
			<div class="spinner"></div>
		</div>
	{:else}
		<div class="stats-grid">
			<StatCard
				title="Total Students"
				value={stats.students}
				icon="👥"
				color="primary"
				link="/dashboard/students"
			/>
			<StatCard
				title="Total Teachers"
				value={stats.teachers}
				icon="👨‍🏫"
				color="success"
				link="/dashboard/teachers"
			/>
			<StatCard
				title="Departments"
				value={stats.departments}
				icon="🏢"
				color="warning"
				link="/dashboard/departments"
			/>
			<StatCard
				title="Schedules"
				value={stats.schedules}
				icon="📅"
				color="info"
				link="/dashboard/schedules"
			/>
		</div>

		<div class="quick-actions card">
			<h2>Quick Actions</h2>
			<div class="actions-grid">
				{#if user?.role === 'admin'}
					<a href="/dashboard/students" class="action-btn">
						<span class="action-icon">👥</span>
						<span>Manage Students</span>
					</a>
					<a href="/dashboard/teachers" class="action-btn">
						<span class="action-icon">👨‍🏫</span>
						<span>Manage Teachers</span>
					</a>
					<a href="/dashboard/schedules" class="action-btn">
						<span class="action-icon">📅</span>
						<span>View Schedules</span>
					</a>
					<a href="/dashboard/absences" class="action-btn">
						<span class="action-icon">📋</span>
						<span>Track Absences</span>
					</a>
				{:else if user?.role === 'teacher'}
					<a href="/dashboard/schedules" class="action-btn">
						<span class="action-icon">📅</span>
						<span>My Schedule</span>
					</a>
					<a href="/dashboard/absences" class="action-btn">
						<span class="action-icon">📋</span>
						<span>Record Absence</span>
					</a>
					<a href="/dashboard/students" class="action-btn">
						<span class="action-icon">👥</span>
						<span>View Students</span>
					</a>
				{:else}
					<a href="/dashboard/schedules" class="action-btn">
						<span class="action-icon">📅</span>
						<span>My Schedule</span>
					</a>
					<a href="/dashboard/absences" class="action-btn">
						<span class="action-icon">📋</span>
						<span>My Absences</span>
					</a>
					<a href="/dashboard/messages" class="action-btn">
						<span class="action-icon">💬</span>
						<span>Messages</span>
					</a>
				{/if}
			</div>
		</div>
	{/if}
</div>

<style>
	.dashboard {
		max-width: 1200px;
		margin: 0 auto;
	}

	.page-header {
		margin-bottom: 2rem;
	}

	.page-header h1 {
		font-size: 2rem;
		margin-bottom: 0.5rem;
	}

	.page-header p {
		color: var(--text-light);
	}

	.stats-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
		gap: 1.5rem;
		margin-bottom: 2rem;
	}

	.quick-actions {
		margin-top: 2rem;
	}

	.quick-actions h2 {
		font-size: 1.25rem;
		margin-bottom: 1.5rem;
	}

	.actions-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
		gap: 1rem;
	}

	.action-btn {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 0.5rem;
		padding: 1.5rem;
		border: 1px solid var(--border);
		border-radius: 0.5rem;
		text-decoration: none;
		color: var(--text);
		transition: all 0.2s;
	}

	.action-btn:hover {
		border-color: var(--primary);
		background-color: rgba(37, 99, 235, 0.05);
		transform: translateY(-2px);
	}

	.action-icon {
		font-size: 2rem;
	}

	@media (max-width: 768px) {
		.page-header h1 {
			font-size: 1.5rem;
		}

		.stats-grid {
			grid-template-columns: 1fr;
		}

		.actions-grid {
			grid-template-columns: repeat(2, 1fr);
		}
	}
</style>
