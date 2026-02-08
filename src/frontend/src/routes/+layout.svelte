<script>
	import "./app.css";
	import { ModeWatcher } from "mode-watcher";
	import { onMount } from "svelte";
	import * as DropdownMenu from "$lib/components/ui/dropdown-menu";
	import { Button } from "$lib/components/ui/button";
	import {
		Search,
		RotateCcw,
		ArrowLeft,
		Home,
		Sun,
		Moon,
		Loader2,
	} from "lucide-svelte";
	import { toggleMode, mode } from "mode-watcher";
	import { colorTheme, customColor } from "$lib/theme";
	import DictionaryModal from "$lib/components/custom/DictionaryModal.svelte";
	import SpotlightSearch from "$lib/components/custom/SpotlightSearch.svelte";
	import Navbar from "$lib/components/custom/Navbar.svelte";
	import { getContrastColor } from "$lib/utils";
	import { getMe, user, authLoading, authInitialCheck } from "$lib/auth";
	import { addWord, fetchVocabData } from "$lib/vocabulary";
	import { navigating } from "$app/stores";
	import { page } from "$app/state";
	import { goto } from "$app/navigation";
	import { fade } from "svelte/transition";
	import { Plus } from "lucide-svelte";

	let { children } = $props();

	// Route Protection Logic
	$effect(() => {
		if ($authLoading) return; // Wait for initial check

		const path = page.url.pathname;
		const publicPaths = ["/", "/login", "/register"];

		if (!$user && !publicPaths.includes(path)) {
			goto("/login");
		}
	});

	let dictionaryModalOpen = $state(false);
	let spotlightOpen = $state(false);
	let notification = $state({ visible: false, message: "" });
	let lookupWord = $state("");

	let contextMenu = $state({
		visible: false,
		x: 0,
		y: 0,
		selectedText: "",
	});

	function handleContextMenu(e) {
		const selection = window.getSelection().toString().trim();
		if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA") {
			if (!selection) return;
		}

		e.preventDefault();
		contextMenu = {
			visible: true,
			x: e.clientX,
			y: e.clientY,
			selectedText: selection,
		};
	}

	function handleClick() {
		if (contextMenu.visible) {
			contextMenu.visible = false;
		}
	}

	function handleLookup() {
		if (contextMenu.selectedText) {
			lookupWord = contextMenu.selectedText;
			dictionaryModalOpen = true;
		}
		contextMenu.visible = false;
	}

	let isAddingVocab = $state(false);

	async function handleAddVocab() {
		if (contextMenu.selectedText) {
			isAddingVocab = true;
			notification = {
				visible: true,
				message: `Đang dịch và lưu "${contextMenu.selectedText}"...`,
			};

			const success = await addWord(contextMenu.selectedText);

			if (success) {
				notification = {
					visible: true,
					message: `Thành công! "${contextMenu.selectedText}" đã ở trong kho từ vựng.`,
				};
			} else {
				notification = {
					visible: true,
					message: `Lỗi: Không thể thêm từ này.`,
				};
			}

			isAddingVocab = false;
			setTimeout(() => {
				if (!isAddingVocab) notification.visible = false;
			}, 3000);
		}
		contextMenu.visible = false;
	}

	let scrollProgress = $state(0);
	let showBackToTop = $state(false);

	onMount(() => {
		getMe();
		authInitialCheck.then(() => {
			fetchVocabData();
		});
		const handleScroll = () => {
			if (contextMenu.visible) contextMenu.visible = false;

			const winScroll =
				document.body.scrollTop || document.documentElement.scrollTop;
			const height =
				document.documentElement.scrollHeight -
				document.documentElement.clientHeight;
			scrollProgress = (winScroll / height) * 100;
			showBackToTop = winScroll > 500;
		};
		window.addEventListener("scroll", handleScroll);
		return () => window.removeEventListener("scroll", handleScroll);
	});

	function scrollToTop() {
		window.scrollTo({ top: 0, behavior: "smooth" });
	}

	let customStyles = $derived(
		$colorTheme === "custom" && $customColor
			? `--primary: ${$customColor}; --ring: ${$customColor}; --primary-foreground: ${getContrastColor($customColor)};`
			: "",
	);
</script>

<ModeWatcher />

<div
	role="presentation"
	oncontextmenu={handleContextMenu}
	onclick={handleClick}
	class="min-h-screen bg-background text-foreground selection:bg-primary selection:text-primary-foreground {$colorTheme}"
	style={customStyles}
>
	<!-- Global Page Background (Grid & Stars) - Moved to Layout for consistency -->
	<div class="fixed inset-0 -z-10 pointer-events-none overflow-hidden">
		<div class="absolute top-0 h-full w-full bg-grid opacity-20"></div>

		<!-- Side Effects (Glows) -->
		<div
			class="absolute top-1/4 -left-64 w-[500px] h-[500px] bg-primary/10 rounded-full blur-[120px] animate-pulse"
		></div>
		<div
			class="absolute bottom-1/4 -right-64 w-[500px] h-[500px] bg-purple-500/10 rounded-full blur-[120px] animate-pulse delay-1000"
		></div>

		<div
			class="absolute top-[15%] left-[10%] w-1 h-1 bg-primary rounded-full animate-slow-pulse opacity-20"
		></div>
		<div
			class="absolute top-[35%] right-[15%] w-1.5 h-1.5 bg-purple-500 rounded-full animate-slow-pulse delay-700 opacity-20"
		></div>
		<div
			class="absolute top-[55%] left-[20%] w-1 h-1 bg-primary rounded-full animate-slow-pulse delay-1000 opacity-20"
		></div>
		<div
			class="absolute top-[75%] right-[20%] w-1.5 h-1.5 bg-purple-400 rounded-full animate-slow-pulse delay-500 opacity-20"
		></div>
		<div
			class="absolute top-[95%] left-[15%] w-1 h-1 bg-primary rounded-full animate-slow-pulse delay-[2s] opacity-20"
		></div>
	</div>

	<!-- Navigation Loading Indicator -->
	{#if $navigating}
		<div
			class="fixed top-0 left-0 right-0 h-1 z-[200] bg-primary/10"
			transition:fade
		>
			<div
				class="h-full bg-primary animate-progress-indefinite w-1/3 shadow-[0_0_15px_var(--primary)]"
			></div>
		</div>
	{/if}

	<!-- Scroll Progress Bar -->
	<div class="fixed top-0 left-0 right-0 h-1 z-[110] pointer-events-none">
		<div
			class="h-full bg-primary transition-all duration-150 ease-out"
			style="width: {scrollProgress}%"
		></div>
	</div>

	{#if !page.url.pathname.match(/^\/reading\/\d+$/)}
		<Navbar />
	{/if}

	<div class="relative z-0">
		{#if $authLoading}
			<div
				class="fixed inset-0 z-[300] bg-background flex items-center justify-center"
				transition:fade
			>
				<div class="flex flex-col items-center gap-4">
					<Loader2 class="h-10 w-10 text-primary animate-spin" />
					<p class="text-sm font-medium animate-pulse">
						Đang kiểm tra quyền truy cập...
					</p>
				</div>
			</div>
		{:else}
			{@render children()}
		{/if}
	</div>

	{#if showBackToTop}
		<button
			transition:fade={{ duration: 200 }}
			onclick={scrollToTop}
			class="fixed bottom-8 right-8 z-[90] p-3 rounded-full bg-primary text-primary-foreground shadow-xl hover:scale-110 active:scale-95 transition-all outline-none"
			aria-label="Back to top"
		>
			<ArrowLeft class="h-6 w-6 rotate-90" />
		</button>
	{/if}

	<DictionaryModal bind:isOpen={dictionaryModalOpen} word={lookupWord} />
	<SpotlightSearch bind:isOpen={spotlightOpen} />

	<!-- Floating Notification -->
	{#if notification.visible}
		<div
			transition:fly={{ y: 20, duration: 300 }}
			class="fixed bottom-24 left-1/2 -translate-x-1/2 z-[200] px-6 py-3 bg-primary text-primary-foreground rounded-full shadow-2xl font-bold flex items-center gap-2"
		>
			{#if isAddingVocab}
				<Loader2 class="h-4 w-4 animate-spin" />
			{:else}
				<div class="bg-white/20 p-1 rounded-full">
					<Plus class="h-4 w-4" />
				</div>
			{/if}
			{notification.message}
		</div>
	{/if}

	{#if contextMenu.visible}
		<div
			class="fixed z-[100] min-w-[200px] rounded-md border bg-popover p-1 text-popover-foreground shadow-md animate-in fade-in zoom-in-95 duration-100"
			style="top: {contextMenu.y}px; left: {contextMenu.x}px;"
		>
			{#if contextMenu.selectedText}
				<button
					class="flex w-full items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none hover:bg-accent hover:text-accent-foreground transition-colors"
					onclick={handleLookup}
				>
					<Search class="h-4 w-4" />
					<span
						>Tra từ "{contextMenu.selectedText.length > 15
							? contextMenu.selectedText.slice(0, 15) + "..."
							: contextMenu.selectedText}"</span
					>
				</button>
				<button
					class="flex w-full items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none hover:bg-accent hover:text-accent-foreground transition-colors"
					onclick={handleAddVocab}
				>
					<Plus class="h-4 w-4" />
					<span>Thêm vào từ vựng</span>
				</button>
				<div class="my-1 h-px bg-muted"></div>
			{/if}

			<button
				class="flex w-full items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none hover:bg-accent hover:text-accent-foreground transition-colors"
				onclick={() => history.back()}
			>
				<ArrowLeft class="h-4 w-4" />
				<span>Quay lại</span>
			</button>

			<button
				class="flex w-full items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none hover:bg-accent hover:text-accent-foreground transition-colors"
				onclick={() => location.reload()}
			>
				<RotateCcw class="h-4 w-4" />
				<span>Tải lại trang</span>
			</button>

			<div class="my-1 h-px bg-muted"></div>

			<button
				class="flex w-full items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none hover:bg-accent hover:text-accent-foreground transition-colors"
				onclick={toggleMode}
			>
				{#if mode.current === "dark"}
					<Sun class="h-4 w-4" />
					<span>Chế độ sáng</span>
				{:else}
					<Moon class="h-4 w-4" />
					<span>Chế độ tối</span>
				{/if}
			</button>
		</div>
	{/if}
</div>

<style>
	:global(body) {
		font-family: "Be Vietnam Pro", sans-serif;
	}

	@keyframes progress-indefinite {
		0% {
			transform: translateX(-100%);
		}
		100% {
			transform: translateX(300%);
		}
	}

	.animate-progress-indefinite {
		animation: progress-indefinite 2s infinite linear;
	}

	@keyframes slow-pulse {
		0%,
		100% {
			opacity: 0.1;
			transform: scale(1);
		}
		50% {
			opacity: 0.3;
			transform: scale(1.1);
		}
	}

	.animate-slow-pulse {
		animation: slow-pulse 8s ease-in-out infinite;
	}
</style>
