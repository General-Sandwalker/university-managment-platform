<script lang="ts">
	export let title: string;
	export let value: number;
	export let icon: string;
	export let color: 'primary' | 'success' | 'danger' | 'warning' | 'info' = 'primary';
	export let link: string = '';
</script>

<a href={link} class="stat-card card {color}">
	<div class="stat-icon">{icon}</div>
	<div class="stat-content">
		<div class="stat-title">{title}</div>
		<div class="stat-value">{value.toLocaleString()}</div>
	</div>
</a>

<style>
	.stat-card {
		display: flex;
		align-items: center;
		gap: 1rem;
		padding: 1.5rem;
		text-decoration: none;
		color: inherit;
		transition: all 0.2s;
		border-left: 4px solid transparent;
	}

	.stat-card:hover {
		transform: translateY(-4px);
		box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
	}

	.stat-card.primary {
		border-left-color: var(--primary);
	}

	.stat-card.primary .stat-icon {
		background-color: rgba(37, 99, 235, 0.1);
		color: var(--primary);
	}

	.stat-card.success {
		border-left-color: var(--success);
	}

	.stat-card.success .stat-icon {
		background-color: rgba(16, 185, 129, 0.1);
		color: var(--success);
	}

	.stat-card.danger {
		border-left-color: var(--danger);
	}

	.stat-card.danger .stat-icon {
		background-color: rgba(239, 68, 68, 0.1);
		color: var(--danger);
	}

	.stat-card.warning {
		border-left-color: var(--warning);
	}

	.stat-card.warning .stat-icon {
		background-color: rgba(245, 158, 11, 0.1);
		color: var(--warning);
	}

	.stat-card.info {
		border-left-color: var(--info);
	}

	.stat-card.info .stat-icon {
		background-color: rgba(59, 130, 246, 0.1);
		color: var(--info);
	}

	.stat-icon {
		width: 60px;
		height: 60px;
		border-radius: 0.5rem;
		display: flex;
		align-items: center;
		justify-content: center;
		font-size: 2rem;
	}

	.stat-content {
		flex: 1;
	}

	.stat-title {
		font-size: 0.875rem;
		color: var(--text-light);
		margin-bottom: 0.25rem;
	}

	.stat-value {
		font-size: 2rem;
		font-weight: 700;
		color: var(--dark);
	}
</style>
