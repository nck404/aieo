import { writable } from 'svelte/store';

export const colorTheme = writable('default');
export const customColor = writable(null);

if (typeof window !== 'undefined') {
    const savedTheme = localStorage.getItem('color-theme');
    if (savedTheme) colorTheme.set(savedTheme);

    const savedColor = localStorage.getItem('custom-color');
    if (savedColor) customColor.set(savedColor);

    colorTheme.subscribe(value => {
        localStorage.setItem('color-theme', value);
        if (value !== 'custom') {
            customColor.set(null);
            localStorage.removeItem('custom-color');
        }
    });

    customColor.subscribe(value => {
        if (value) {
            localStorage.setItem('custom-color', value);
        }
    });
}
