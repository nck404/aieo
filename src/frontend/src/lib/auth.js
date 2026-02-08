import { writable } from 'svelte/store';
import { browser } from '$app/environment';

export const user = writable(null);
export const token = writable(browser ? localStorage.getItem('auth_token') : null);
export const authLoading = writable(true);
let resolveAuth;
export const authInitialCheck = new Promise(res => resolveAuth = res);

if (browser) {
    token.subscribe(value => {
        if (value) {
            localStorage.setItem('auth_token', value);
        } else {
            localStorage.removeItem('auth_token');
        }
    });
}

import { PUBLIC_API_URL } from '$env/static/public';

const API_BASE = `${PUBLIC_API_URL}/auth`;

export async function login(username, password) {
    try {
        const res = await fetch(`${API_BASE}/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        
        const data = await res.json();
        if (!res.ok) throw new Error(data.msg || 'Login failed');
        
        token.set(data.access_token);
        await getMe();
        return { success: true };
    } catch (err) {
        return { success: false, error: err.message };
    }
}

export async function register(username, email, password, recaptcha_token) {
    try {
        const res = await fetch(`${API_BASE}/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, email, password, recaptcha_token })
        });
        
        const data = await res.json();
        if (!res.ok) throw new Error(data.msg || 'Registration failed');
        
        return { success: true };
    } catch (err) {
        return { success: false, error: err.message };
    }
}

export async function getMe() {
    const currentToken = browser ? localStorage.getItem('auth_token') : null;
    if (!currentToken) {
        authLoading.set(false);
        return;
    }

    try {
        const res = await fetch(`${API_BASE}/me`, {
            headers: {
                'Authorization': `Bearer ${currentToken}`
            }
        });
        
        const data = await res.json();
        if (res.ok) {
            user.set(data);
        } else {
            token.set(null);
            user.set(null);
        }
    } catch (err) {
        token.set(null);
        user.set(null);
    } finally {
        authLoading.set(false);
        if (resolveAuth) resolveAuth();
    }
}

export function logout() {
    token.set(null);
    user.set(null);
    if (browser) window.location.href = '/login';
}
