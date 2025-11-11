<script lang="ts">
	import { createEventDispatcher } from 'svelte';

	export let title: string;
	const dispatch = createEventDispatcher();

	function close() {
		dispatch('close');
	}
</script>

<div class="modal-overlay" on:click={close} on:keydown={(e) => e.key === 'Escape' && close()}>
	<div class="modal" on:click|stopPropagation on:keydown|stopPropagation>
		<div class="modal-header">
			<h3 class="modal-title">{title}</h3>
			<button class="modal-close" on:click={close}>×</button>
		</div>
		<div class="modal-body">
			<slot />
		</div>
	</div>
</div>

<style>
	.modal-overlay {
		position: fixed;
		top: 0;
		left: 0;
		right: 0;
		bottom: 0;
		background-color: rgba(0, 0, 0, 0.5);
		display: flex;
		align-items: center;
		justify-content: center;
		z-index: 1000;
	}

	.modal {
		background-color: var(--bg);
		border-radius: 0.5rem;
		padding: 0;
		max-width: 600px;
		width: 90%;
		max-height: 90vh;
		overflow-y: auto;
	}

	.modal-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 1.5rem;
		border-bottom: 1px solid var(--border);
	}

	.modal-title {
		font-size: 1.25rem;
		font-weight: 600;
		margin: 0;
	}

	.modal-close {
		background: none;
		border: none;
		font-size: 2rem;
		color: var(--text-light);
		padding: 0;
		width: 2rem;
		height: 2rem;
		display: flex;
		align-items: center;
		justify-content: center;
		cursor: pointer;
		line-height: 1;
	}

	.modal-close:hover {
		color: var(--text);
	}

	.modal-body {
		padding: 1.5rem;
	}
</style>
