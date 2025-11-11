<script lang="ts">
	import { authStore, type User } from '$lib/stores/auth';

	export let user: User;

	function handleLogout() {
		authStore.logout();
	}
</script>

<header class="header">
	<div class="header-content">
		<div class="header-title">
			<h1>University Management Platform</h1>
		</div>

		<div class="header-actions">
			<button class="btn btn-outline" on:click={handleLogout}>
				<span>🚪</span>
				<span>Logout</span>
			</button>
		</div>
	</div>
</header>

<style>
	.header {
		background-color: var(--bg);
		border-bottom: 1px solid var(--border);
		padding: 1rem 2rem;
	}

	.header-content {
		display: flex;
		justify-content: space-between;
		align-items: center;
	}

	.header-title h1 {
		font-size: 1.25rem;
		margin: 0;
	}

	.header-actions {
		display: flex;
		gap: 1rem;
		align-items: center;
	}

	@media (max-width: 768px) {
		.header {
			padding: 1rem;
		}

		.header-title h1 {
			font-size: 1rem;
		}

		.btn span:last-child {
			display: none;
		}
	}
</style>
