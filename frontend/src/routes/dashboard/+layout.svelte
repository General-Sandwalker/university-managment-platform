<script lang="ts">
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import { page } from '$app/stores';
	import { authStore, type User } from '$lib/stores/auth';
	import Sidebar from '$lib/components/Sidebar.svelte';
	import Header from '$lib/components/Header.svelte';

	let user: User | null = null;
	let isAuthenticated = false;
	let isLoading = true;

	authStore.subscribe((state) => {
		user = state.user;
		isAuthenticated = state.isAuthenticated;
		isLoading = state.isLoading;
	});

	onMount(() => {
		// Check authentication on mount
		if (!isLoading && !isAuthenticated) {
			goto('/login');
		}
	});

	$: if (!isLoading && !isAuthenticated) {
		goto('/login');
	}
</script>

{#if isLoading}
	<div class="loading">
		<div class="spinner"></div>
	</div>
{:else if isAuthenticated && user}
	<div class="dashboard-layout">
		<Sidebar {user} />
		<div class="main-content">
			<Header {user} />
			<div class="content">
				<slot />
			</div>
		</div>
	</div>
{/if}

<style>
	.dashboard-layout {
		display: flex;
		min-height: 100vh;
	}

	.main-content {
		flex: 1;
		display: flex;
		flex-direction: column;
	}

	.content {
		flex: 1;
		padding: 2rem;
		background-color: var(--bg-secondary);
	}

	@media (max-width: 768px) {
		.content {
			padding: 1rem;
		}
	}
</style>
