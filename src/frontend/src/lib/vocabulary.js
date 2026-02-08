import { writable, get } from 'svelte/store';
import { browser } from '$app/environment';
import { token } from './auth';

import { PUBLIC_API_URL } from '$env/static/public';

const API_BASE = `${PUBLIC_API_URL}/vocab`;

export const vocabulary = writable({
    folders: [],
    words: []
});

export async function fetchVocabData() {
    const currentToken = get(token);
    if (!currentToken) return;

    try {
        const res = await fetch(`${API_BASE}/data`, {
            headers: { 'Authorization': `Bearer ${currentToken}` }
        });
        if (res.ok) {
            const data = await res.json();
            vocabulary.set(data);
        }
    } catch (err) {
        console.error('Fetch vocab error:', err);
    }
}

export async function addWord(word, folderId = null) {
    const currentToken = get(token);
    if (!currentToken) return false;

    try {
        // Step 1: Simulate "AI/Dictionary" translation and definition lookup (with delay)
        // In a real app, this could call a Dictionary API
        const simulatedDelay = (ms) => new Promise(res => setTimeout(res, ms));
        await simulatedDelay(800); 

        // Step 2: Prepare default folders if folderId is missing
        if (!folderId) {
            const currentVocab = get(vocabulary);
            if (currentVocab.folders.length > 0) {
                folderId = currentVocab.folders[0].id;
            }
        }

        const res = await fetch(`${API_BASE}/word`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${currentToken}`
            },
            body: JSON.stringify({ 
                word, 
                folderId, 
                definition: `Đã tự động dịch cho "${word}"...`, // Placeholder for better AI logic later
                notes: 'Được thêm từ nội dung trang web.'
            })
        });
        
        if (res.ok) {
            await fetchVocabData();
            return true;
        } else {
            const error = await res.json();
            console.error('Backend error adding word:', error);
        }
    } catch (err) {
        console.error('Network/Add word error:', err);
    }
    return false;
}

export async function moveWord(wordId, targetFolderId) {
    const currentToken = get(token);
    if (!currentToken) return;

    try {
        const res = await fetch(`${API_BASE}/word/${wordId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${currentToken}`
            },
            body: JSON.stringify({ folderId: targetFolderId })
        });
        if (res.ok) {
            await fetchVocabData();
        }
    } catch (err) {
        console.error('Move word error:', err);
    }
}

export async function updateWord(wordId, updates) {
    const currentToken = get(token);
    if (!currentToken) return;

    try {
        const res = await fetch(`${API_BASE}/word/${wordId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${currentToken}`
            },
            body: JSON.stringify(updates)
        });
        if (res.ok) {
            await fetchVocabData();
        }
    } catch (err) {
        console.error('Update word error:', err);
    }
}

export async function deleteWord(wordId) {
    const currentToken = get(token);
    if (!currentToken) return;

    try {
        const res = await fetch(`${API_BASE}/word/${wordId}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${currentToken}` }
        });
        if (res.ok) {
            await fetchVocabData();
        }
    } catch (err) {
        console.error('Delete word error:', err);
    }
}

export async function addFolder(name, color = '#3b82f6') {
    const currentToken = get(token);
    if (!currentToken) return;

    try {
        const res = await fetch(`${API_BASE}/folder`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${currentToken}`
            },
            body: JSON.stringify({ name, color })
        });
        if (res.ok) {
            await fetchVocabData();
            return true;
        }
    } catch (err) {
        console.error('Add folder error:', err);
    }
    return false;
}

export async function deleteFolder(folderId) {
    const currentToken = get(token);
    if (!currentToken) return;

    try {
        const res = await fetch(`${API_BASE}/folder/${folderId}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${currentToken}` }
        });
        if (res.ok) {
            await fetchVocabData();
            return true;
        }
    } catch (err) {
        console.error('Delete folder error:', err);
    }
    return false;
}
