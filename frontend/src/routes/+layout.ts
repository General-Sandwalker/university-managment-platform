import { redirect } from '@sveltejs/kit';
import type { LayoutLoad } from './$types';

export const load: LayoutLoad = async ({ url }) => {
	// Redirect root to dashboard or login
	if (url.pathname === '/') {
		throw redirect(302, '/dashboard');
	}
};
