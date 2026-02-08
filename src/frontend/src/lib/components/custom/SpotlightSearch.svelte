<script>
    import { onMount } from "svelte";
    import { fade, fly, scale } from "svelte/transition";
    import { goto } from "$app/navigation";
    import {
        Search,
        BookOpen,
        Headphones,
        Brain,
        Home,
        User,
        Settings,
        Github,
        Twitter,
        Facebook,
        Command,
        LayoutDashboard,
        Trophy,
    } from "lucide-svelte";

    let { isOpen = $bindable(false) } = $props();
    let searchTerm = $state("");
    let selectedIndex = $state(0);

    const data = [
        {
            group: "Internal Pages",
            items: [
                { title: "Trang chủ", href: "/", icon: Home },
                { title: "Reading Library", href: "/reading", icon: BookOpen },
                {
                    title: "Listening Focus",
                    href: "/listening",
                    icon: Headphones,
                },
                {
                    title: "Vocabulary Mastery",
                    href: "/vocabulary",
                    icon: Brain,
                },
                { title: "IELTS Dashboard", href: "/ielts", icon: Trophy },
                { title: "Hướng dẫn học", href: "/docs", icon: BookOpen },
                { title: "Profile Settings", href: "/account", icon: Settings },
            ],
        },
        {
            group: "Social Media",
            items: [
                {
                    title: "GitHub Repository",
                    href: "https://github.com",
                    icon: Github,
                },
                {
                    title: "Twitter / X",
                    href: "https://twitter.com",
                    icon: Twitter,
                },
                {
                    title: "Facebook Page",
                    href: "https://facebook.com",
                    icon: Facebook,
                },
            ],
        },
    ];

    let filteredData = $derived(
        data
            .map((group) => ({
                ...group,
                items: group.items.filter((item) =>
                    item.title.toLowerCase().includes(searchTerm.toLowerCase()),
                ),
            }))
            .filter((group) => group.items.length > 0),
    );

    let flatItems = $derived(filteredData.flatMap((g) => g.items));

    onMount(() => {
        const handleKeyDown = (e) => {
            if ((e.ctrlKey || e.metaKey) && e.key === "k") {
                e.preventDefault();
                isOpen = !isOpen;
            }
            if (!isOpen) return;

            if (e.key === "ArrowDown") {
                e.preventDefault();
                selectedIndex = (selectedIndex + 1) % flatItems.length;
            } else if (e.key === "ArrowUp") {
                e.preventDefault();
                selectedIndex =
                    (selectedIndex - 1 + flatItems.length) % flatItems.length;
            } else if (e.key === "Enter") {
                e.preventDefault();
                const item = flatItems[selectedIndex];
                if (item) {
                    if (item.href.startsWith("http")) {
                        window.open(item.href, "_blank");
                    } else {
                        goto(item.href);
                    }
                    isOpen = false;
                }
            } else if (e.key === "Escape") {
                isOpen = false;
            }
        };

        window.addEventListener("keydown", handleKeyDown);
        return () => window.removeEventListener("keydown", handleKeyDown);
    });

    $effect(() => {
        if (isOpen) {
            searchTerm = "";
            selectedIndex = 0;
            // Focus input might need a bit of delay for transition
            setTimeout(() => {
                document.getElementById("spotlight-input")?.focus();
            }, 50);
        }
    });
</script>

{#if isOpen}
    <!-- Backdrop -->
    <div
        class="fixed inset-0 z-[100] bg-background/40 backdrop-blur-md"
        transition:fade={{ duration: 200 }}
        onclick={() => (isOpen = false)}
        role="presentation"
    ></div>

    <!-- Dialog -->
    <div
        class="fixed top-[15%] left-1/2 -translate-x-1/2 w-full max-w-xl z-[101] px-4"
        transition:fly={{ y: 20, duration: 300 }}
    >
        <div
            class="bg-card border rounded-2xl shadow-2xl overflow-hidden ring-1 ring-black/5"
        >
            <!-- Search Input Wrapper -->
            <div class="flex items-center gap-3 px-6 py-4 border-b bg-muted/30">
                <Search class="h-5 w-5 text-muted-foreground" />
                <input
                    id="spotlight-input"
                    bind:value={searchTerm}
                    placeholder="Search pages, routes, or socials..."
                    class="flex-1 bg-transparent border-none outline-none text-lg font-medium placeholder:text-muted-foreground/60"
                    autocomplete="off"
                />
                <div
                    class="flex items-center gap-1 px-2 py-1 rounded border bg-background text-[10px] font-bold text-muted-foreground uppercase"
                >
                    Esc
                </div>
            </div>

            <!-- Results List -->
            <div class="max-h-[400px] overflow-y-auto p-2 custom-scrollbar">
                {#if filteredData.length === 0}
                    <div class="py-12 text-center text-muted-foreground">
                        <Search class="h-10 w-10 mx-auto mb-4 opacity-20" />
                        <p>
                            No results found for "<span class="text-foreground"
                                >{searchTerm}</span
                            >"
                        </p>
                    </div>
                {:else}
                    {#each filteredData as group}
                        <div
                            class="px-4 py-2 text-[10px] font-bold uppercase tracking-widest text-muted-foreground/60 select-none"
                        >
                            {group.group}
                        </div>
                        <div class="space-y-1 mb-2">
                            {#each group.items as item}
                                {@const isSelected =
                                    flatItems[selectedIndex] === item}
                                <a
                                    href={item.href}
                                    class="flex items-center justify-between px-4 py-3 rounded-xl transition-all {isSelected
                                        ? 'bg-primary text-primary-foreground'
                                        : 'hover:bg-muted'}"
                                    onclick={() => (isOpen = false)}
                                >
                                    <div class="flex items-center gap-3">
                                        <div
                                            class="p-2 rounded-lg {isSelected
                                                ? 'bg-white/10'
                                                : 'bg-muted'}"
                                        >
                                            <item.icon class="h-5 w-5" />
                                        </div>
                                        <span class="font-medium"
                                            >{item.title}</span
                                        >
                                    </div>
                                    {#if isSelected}
                                        <div
                                            class="text-[10px] font-bold uppercase tracking-tighter opacity-80"
                                            in:scale
                                        >
                                            Enter to visit
                                        </div>
                                    {/if}
                                </a>
                            {/each}
                        </div>
                    {/each}
                {/if}
            </div>

            <!-- Footer -->
            <div
                class="px-6 py-3 border-t bg-muted/10 flex items-center justify-between text-[10px] font-medium text-muted-foreground"
            >
                <div class="flex gap-4">
                    <span class="flex items-center gap-1"
                        ><Command class="h-3 w-3" /> + K to search</span
                    >
                    <span class="flex items-center gap-1">↑↓ to navigate</span>
                </div>
                <span>AIEO Spotlight</span>
            </div>
        </div>
    </div>
{/if}

<style>
    .custom-scrollbar::-webkit-scrollbar {
        width: 4px;
    }
    .custom-scrollbar::-webkit-scrollbar-thumb {
        background: oklch(0.551 0.027 264.364 / 0.1);
        border-radius: 20px;
    }
</style>
