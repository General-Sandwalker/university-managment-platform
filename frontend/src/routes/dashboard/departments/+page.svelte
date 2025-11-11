<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$lib/api';
	import { handleError } from '$lib/utils';
	import Modal from '$lib/components/Modal.svelte';

	interface Department {
		id: string;
		nom_departement: string;
		description?: string;
		created_at: string;
	}

	let departments: Department[] = [];
	let loading = true;
	let showModal = false;
	let editingDepartment: Department | null = null;
	let formData = {
		nom_departement: '',
		description: ''
	};
	let error = '';
	let success = '';

	onMount(async () => {
		await loadDepartments();
	});

	async function loadDepartments() {
		try {
			loading = true;
			const response = await api.getDepartments();
			departments = response.items || response;
		} catch (err) {
			error = handleError(err);
		} finally {
			loading = false;
		}
	}

	function openModal(department: Department | null = null) {
		editingDepartment = department;
		if (department) {
			formData = {
				nom_departement: department.nom_departement,
				description: department.description || ''
			};
		} else {
			formData = { nom_departement: '', description: '' };
		}
		showModal = true;
		error = '';
	}

	function closeModal() {
		showModal = false;
		editingDepartment = null;
		formData = { nom_departement: '', description: '' };
	}

	async function handleSubmit() {
		try {
			error = '';
			if (editingDepartment) {
				await api.updateDepartment(editingDepartment.id, formData);
				success = 'Department updated successfully';
			} else {
				await api.createDepartment(formData);
				success = 'Department created successfully';
			}
			await loadDepartments();
			closeModal();
			setTimeout(() => (success = ''), 3000);
		} catch (err) {
			error = handleError(err);
		}
	}

	async function handleDelete(id: string) {
		if (!confirm('Are you sure you want to delete this department?')) return;

		try {
			await api.deleteDepartment(id);
			success = 'Department deleted successfully';
			await loadDepartments();
			setTimeout(() => (success = ''), 3000);
		} catch (err) {
			error = handleError(err);
		}
	}
</script>

<svelte:head>
	<title>Departments - University Management</title>
</svelte:head>

<div class="page">
	<div class="page-header">
		<h1>Departments</h1>
		<button class="btn btn-primary" on:click={() => openModal()}>
			<span>➕</span>
			<span>Add Department</span>
		</button>
	</div>

	{#if success}
		<div class="alert alert-success">{success}</div>
	{/if}

	{#if error && !showModal}
		<div class="alert alert-danger">{error}</div>
	{/if}

	{#if loading}
		<div class="loading">
			<div class="spinner"></div>
		</div>
	{:else}
		<div class="card">
			<table class="table">
				<thead>
					<tr>
						<th>Name</th>
						<th>Description</th>
						<th>Created</th>
						<th>Actions</th>
					</tr>
				</thead>
				<tbody>
					{#each departments as department}
						<tr>
							<td><strong>{department.nom_departement}</strong></td>
							<td>{department.description || '-'}</td>
							<td>{new Date(department.created_at).toLocaleDateString()}</td>
							<td>
								<div class="actions">
									<button
										class="btn btn-sm btn-outline"
										on:click={() => openModal(department)}
									>
										✏️ Edit
									</button>
									<button
										class="btn btn-sm btn-danger"
										on:click={() => handleDelete(department.id)}
									>
										🗑️ Delete
									</button>
								</div>
							</td>
						</tr>
					{:else}
						<tr>
							<td colspan="4" class="text-center">No departments found</td>
						</tr>
					{/each}
				</tbody>
			</table>
		</div>
	{/if}
</div>

{#if showModal}
	<Modal title={editingDepartment ? 'Edit Department' : 'Add Department'} on:close={closeModal}>
		<form on:submit|preventDefault={handleSubmit}>
			{#if error}
				<div class="alert alert-danger">{error}</div>
			{/if}

			<div class="form-group">
				<label for="nom_departement" class="form-label">Department Name *</label>
				<input
					id="nom_departement"
					type="text"
					class="form-control"
					bind:value={formData.nom_departement}
					required
				/>
			</div>

			<div class="form-group">
				<label for="description" class="form-label">Description</label>
				<textarea
					id="description"
					class="form-control"
					bind:value={formData.description}
					rows="3"
				></textarea>
			</div>

			<div class="modal-actions">
				<button type="button" class="btn btn-outline" on:click={closeModal}>Cancel</button>
				<button type="submit" class="btn btn-primary">
					{editingDepartment ? 'Update' : 'Create'}
				</button>
			</div>
		</form>
	</Modal>
{/if}

<style>
	.page {
		max-width: 1200px;
		margin: 0 auto;
	}

	.page-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		margin-bottom: 2rem;
	}

	.page-header h1 {
		font-size: 2rem;
		margin: 0;
	}

	.actions {
		display: flex;
		gap: 0.5rem;
	}

	.btn-sm {
		padding: 0.25rem 0.75rem;
		font-size: 0.75rem;
	}

	.text-center {
		text-align: center;
		padding: 2rem;
		color: var(--text-light);
	}

	.modal-actions {
		display: flex;
		justify-content: flex-end;
		gap: 0.5rem;
		margin-top: 1.5rem;
	}

	textarea.form-control {
		resize: vertical;
		min-height: 80px;
	}
</style>
