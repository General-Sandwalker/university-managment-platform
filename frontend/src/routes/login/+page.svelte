<script lang="ts">
	import { authStore } from '$lib/stores/auth';
	import { goto } from '$app/navigation';

	let login = '';
	let password = '';
	let error = '';
	let loading = false;

	async function handleSubmit() {
		error = '';
		loading = true;

		const result = await authStore.login(login, password);

		if (!result.success) {
			error = result.error || 'Login failed';
			loading = false;
		}
	}
</script>

<svelte:head>
	<title>Login - University Management</title>
</svelte:head>

<div class="login-container">
	<div class="login-card card">
		<div class="login-header">
			<h1>University Management</h1>
			<p>Sign in to your account</p>
		</div>

		{#if error}
			<div class="alert alert-danger">
				{error}
			</div>
		{/if}

		<form on:submit|preventDefault={handleSubmit}>
			<div class="form-group">
				<label for="login" class="form-label">Login</label>
				<input
					id="login"
					type="text"
					class="form-control"
					bind:value={login}
					required
					placeholder="Enter your login"
					disabled={loading}
				/>
			</div>

			<div class="form-group">
				<label for="password" class="form-label">Password</label>
				<input
					id="password"
					type="password"
					class="form-control"
					bind:value={password}
					required
					placeholder="Enter your password"
					disabled={loading}
				/>
			</div>

			<button type="submit" class="btn btn-primary btn-block" disabled={loading}>
				{loading ? 'Signing in...' : 'Sign In'}
			</button>
		</form>

		<div class="login-footer">
			<p>Default credentials: admin / Admin123!</p>
		</div>
	</div>
</div>

<style>
	.login-container {
		min-height: 100vh;
		display: flex;
		align-items: center;
		justify-content: center;
		padding: 1rem;
		background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
	}

	.login-card {
		width: 100%;
		max-width: 400px;
	}

	.login-header {
		text-align: center;
		margin-bottom: 2rem;
	}

	.login-header h1 {
		font-size: 1.75rem;
		margin-bottom: 0.5rem;
	}

	.login-header p {
		color: var(--text-light);
		font-size: 0.875rem;
	}

	.btn-block {
		width: 100%;
		justify-content: center;
	}

	.login-footer {
		margin-top: 1.5rem;
		padding-top: 1.5rem;
		border-top: 1px solid var(--border);
		text-align: center;
	}

	.login-footer p {
		font-size: 0.75rem;
		color: var(--text-light);
	}
</style>
