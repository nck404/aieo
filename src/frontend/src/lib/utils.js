import { clsx, } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs) {
	return twMerge(clsx(inputs));
}

export function getContrastColor(hexcolor) {
	if (!hexcolor) return "#ffffff";
	// If hexcolor is "transparent" or doesn't start with #, return white
	if (hexcolor.indexOf("#") !== 0) return "#ffffff";
	
	const r = parseInt(hexcolor.substr(1, 2), 16);
	const g = parseInt(hexcolor.substr(3, 2), 16);
	const b = parseInt(hexcolor.substr(5, 2), 16);
	const yiq = (r * 299 + g * 587 + b * 114) / 1000;
	return yiq >= 128 ? "#000000" : "#ffffff";
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any