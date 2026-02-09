<script>
    import { Button } from "$lib/components/ui/button";
    import * as DropdownMenu from "$lib/components/ui/dropdown-menu";
    import {
        Sun,
        Moon,
        Languages,
        Menu,
        User,
        Settings,
        Palette,
        Check,
        Command,
        Search,
        LogIn,
        ShieldCheck,
    } from "lucide-svelte";
    import { toggleMode, mode } from "mode-watcher";
    import { onMount, untrack } from "svelte";
    import { fly } from "svelte/transition";
    import { colorTheme, customColor } from "$lib/theme";
    import { user, logout } from "$lib/auth";
    import iro from "@jaames/iro";
    import { Trophy } from "lucide-svelte";

    let scrolled = $state(false);
    let mobileMenuOpen = $state(false);
    let pickerElement = $state(null);

    const themes = [
        { id: "default", name: "Blue", color: "bg-blue-500" },
        { id: "theme-pink", name: "Pink", color: "bg-pink-500" },
        { id: "theme-red", name: "Red", color: "bg-red-500" },
        { id: "theme-purple", name: "Purple", color: "bg-purple-500" },
        { id: "theme-yellow", name: "Yellow", color: "bg-yellow-500" },
    ];

    let pickerInstance = null;

    $effect(() => {
        // This effect reacts to pickerElement (when the submenu opens/closes)
        if (pickerElement) {
            // Use untrack for dependencies we don't want to trigger re-runs
            const ColorPicker = untrack(
                () =>
                    iro.ColorPicker || (iro.default && iro.default.ColorPicker),
            );
            const ui = untrack(() => iro.ui || (iro.default && iro.default.ui));

            if (!ColorPicker || !ui) return;

            // Only create if we don't have an instance or if the container was cleared
            if (!pickerInstance || pickerElement.innerHTML === "") {
                const initialColor = untrack(() => $customColor) || "#3b82f6";

                pickerInstance = new ColorPicker(pickerElement, {
                    width: 160,
                    color: initialColor,
                    layout: [
                        { component: ui.Wheel },
                        {
                            component: ui.Slider,
                            options: { sliderType: "value" },
                        },
                    ],
                });

                pickerInstance.on("color:change", function (color) {
                    // Update the stores without triggering this effect
                    untrack(() => {
                        customColor.set(color.hexString);
                        colorTheme.set("custom");
                    });
                });
            }

            return () => {
                // When pickerElement disappears (menu closes)
                if (pickerInstance) {
                    pickerInstance = null;
                }
                if (pickerElement) {
                    pickerElement.innerHTML = "";
                }
            };
        }
    });

    onMount(() => {
        const handleScroll = () => {
            scrolled = window.scrollY > 20;
        };
        window.addEventListener("scroll", handleScroll);
        return () => window.removeEventListener("scroll", handleScroll);
    });
</script>

<header
    class="fixed top-0 z-50 w-full transition-all duration-300 {scrolled
        ? 'bg-background/80 backdrop-blur-md border-b'
        : 'bg-transparent'}"
>
    <div class="container mx-auto px-4 h-16 flex items-center justify-between">
        <div class="flex items-center gap-2">
            <a href="/" class="flex items-center gap-2 group">
                <div
                    class="w-8 h-8 bg-primary rounded-lg flex items-center justify-center text-primary-foreground font-bold text-lg shadow-lg group-hover:scale-110 transition-transform"
                >
                    A
                </div>
                <span class="text-xl font-bold tracking-tight">AIEO</span>
            </a>

            <nav class="hidden md:flex ml-10 gap-6">
                <a
                    href="/reading"
                    class="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                    >Reading</a
                >
                <a
                    href="/listening"
                    class="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                    >Listening</a
                >
                <a
                    href="/vocabulary"
                    class="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                    >Vocabulary</a
                >
                <a
                    href="/docs"
                    class="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                    >Hướng dẫn</a
                >
                <a
                    href="/about"
                    class="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                    >About</a
                >
                {#if $user && $user.is_admin}
                    <a
                        href="/admin/ielts"
                        class="text-sm font-bold text-primary hover:text-primary/80 transition-colors flex items-center gap-1"
                    >
                        <ShieldCheck class="h-4 w-4" /> Admin
                    </a>
                {/if}
            </nav>
        </div>

        <div class="flex items-center gap-2">
            <!-- Spotlight Trigger -->
            <button
                class="hidden lg:flex items-center gap-2 px-3 py-1.5 rounded-lg border bg-muted/30 hover:bg-muted font-medium text-muted-foreground transition-all cursor-pointer mr-2 active:scale-95"
                onclick={() => {
                    const event = new KeyboardEvent("keydown", {
                        key: "k",
                        ctrlKey: true,
                        bubbles: true,
                    });
                    window.dispatchEvent(event);
                }}
            >
                <Search class="h-4 w-4" />
                <span class="text-xs">Search...</span>
                <div
                    class="flex items-center gap-1 ml-4 px-1.5 py-0.5 rounded border bg-background text-[10px] font-bold"
                >
                    <Command class="h-3 w-3" /> K
                </div>
            </button>

            <Button
                variant="ghost"
                size="icon"
                onclick={() => {
                    const event = new KeyboardEvent("keydown", {
                        key: "k",
                        ctrlKey: true,
                        bubbles: true,
                    });
                    window.dispatchEvent(event);
                }}
                class="lg:hidden"
            >
                <Search class="h-5 w-5" />
            </Button>
            <Button
                variant="ghost"
                size="icon"
                onclick={toggleMode}
                class="hidden sm:inline-flex"
            >
                {#if mode.current === "dark"}
                    <Sun class="h-[1.2rem] w-[1.2rem]" />
                {:else}
                    <Moon class="h-[1.2rem] w-[1.2rem]" />
                {/if}
            </Button>

            <DropdownMenu.Root>
                <DropdownMenu.Trigger asChild>
                    {#snippet child({ props })}
                        <Button
                            {...props}
                            variant="ghost"
                            size="icon"
                            class="hidden sm:inline-flex"
                        >
                            <Palette class="h-[1.2rem] w-[1.2rem]" />
                        </Button>
                    {/snippet}
                </DropdownMenu.Trigger>
                <DropdownMenu.Content align="end" class="w-48">
                    <DropdownMenu.Label>Theme Settings</DropdownMenu.Label>
                    <DropdownMenu.Separator />
                    {#each themes as t}
                        <DropdownMenu.Item
                            onclick={() => colorTheme.set(t.id)}
                            class="flex items-center justify-between"
                        >
                            <div class="flex items-center gap-2">
                                <div
                                    class="w-3 h-3 rounded-full {t.color}"
                                ></div>
                                <span>{t.name}</span>
                            </div>
                            {#if $colorTheme === t.id}
                                <Check class="h-4 w-4" />
                            {/if}
                        </DropdownMenu.Item>
                    {/each}
                    <DropdownMenu.Separator />

                    <DropdownMenu.Sub>
                        <DropdownMenu.SubTrigger
                            class="flex items-center justify-between"
                        >
                            <div class="flex items-center gap-2">
                                <div
                                    class="w-3 h-3 rounded-full border border-dashed border-foreground/30 flex items-center justify-center overflow-hidden"
                                    style={$customColor
                                        ? `background-color: ${$customColor}`
                                        : "background: conic-gradient(from 180deg at 50% 50%, #ff4545 0deg, #3ad5ff 120deg, #97ff31 240deg, #ff4545 360deg)"}
                                ></div>
                                <span>Custom Picker</span>
                            </div>
                            {#if $colorTheme === "custom"}
                                <Check class="h-4 w-4" />
                            {/if}
                        </DropdownMenu.SubTrigger>
                        <DropdownMenu.SubContent class="p-3">
                            <div
                                class="color-picker-container scale-90 origin-top-left"
                                bind:this={pickerElement}
                            ></div>
                        </DropdownMenu.SubContent>
                    </DropdownMenu.Sub>
                </DropdownMenu.Content>
            </DropdownMenu.Root>

            <div class="hidden md:flex items-center gap-2 ml-2">
                {#if $user}
                    <DropdownMenu.Root>
                        <DropdownMenu.Trigger asChild>
                            {#snippet child({ props })}
                                <Button
                                    {...props}
                                    variant="ghost"
                                    class="flex items-center gap-2 pr-2"
                                >
                                    <div
                                        class="w-8 h-8 rounded-full bg-primary/10 flex items-center justify-center overflow-hidden border border-primary/20"
                                    >
                                        {#if $user.avatar_url}
                                            <img
                                                src={$user.avatar_url}
                                                alt={$user.username}
                                                class="w-full h-full object-cover"
                                            />
                                        {:else}
                                            <User
                                                class="h-4 w-4 text-primary"
                                            />
                                        {/if}
                                    </div>
                                    <span class="font-bold text-sm"
                                        >{$user.username}</span
                                    >
                                </Button>
                            {/snippet}
                        </DropdownMenu.Trigger>
                        <DropdownMenu.Content align="end" class="w-56">
                            <DropdownMenu.Label class="font-normal">
                                <div class="flex flex-col space-y-1">
                                    <p class="text-sm font-medium leading-none">
                                        {$user.username}
                                    </p>
                                    <p
                                        class="text-xs leading-none text-muted-foreground"
                                    >
                                        {$user.email}
                                    </p>
                                </div>
                            </DropdownMenu.Label>
                            <DropdownMenu.Separator />
                            <DropdownMenu.Item>
                                <a
                                    href="/account"
                                    class="flex items-center w-full"
                                >
                                    <Settings class="mr-2 h-4 w-4" />
                                    <span>Cài đặt tài khoản</span>
                                </a>
                            </DropdownMenu.Item>
                            <DropdownMenu.Item>
                                <a
                                    href="/user"
                                    class="flex items-center w-full"
                                >
                                    <Trophy class="mr-2 h-4 w-4" />
                                    <span>Tiến độ học tập</span>
                                </a>
                            </DropdownMenu.Item>
                            <DropdownMenu.Separator />
                            <DropdownMenu.Item
                                onclick={logout}
                                class="text-destructive focus:bg-destructive/10 focus:text-destructive"
                            >
                                <LogIn class="mr-2 h-4 w-4 rotate-180" />
                                <span>Đăng xuất</span>
                            </DropdownMenu.Item>
                        </DropdownMenu.Content>
                    </DropdownMenu.Root>
                {:else}
                    <Button variant="ghost" href="/login">Log in</Button>
                    <Button href="/register">Get Started</Button>
                {/if}
            </div>

            <Button
                variant="ghost"
                size="icon"
                class="md:hidden"
                onclick={() => (mobileMenuOpen = !mobileMenuOpen)}
            >
                <Menu class="h-5 w-5" />
            </Button>
        </div>
    </div>

    {#if mobileMenuOpen}
        <div
            class="md:hidden border-b bg-background/95 backdrop-blur-md px-4 py-8 flex flex-col gap-4 shadow-xl"
            transition:fly={{ y: -20, duration: 200 }}
        >
            <a
                href="/reading"
                class="text-lg font-semibold"
                onclick={() => (mobileMenuOpen = false)}>Reading</a
            >
            <a
                href="/listening"
                class="text-lg font-semibold"
                onclick={() => (mobileMenuOpen = false)}>Listening</a
            >
            <a
                href="/vocabulary"
                class="text-lg font-semibold"
                onclick={() => (mobileMenuOpen = false)}>Vocabulary</a
            >
            <div class="pt-4 border-t flex flex-col gap-2">
                <Button
                    variant="outline"
                    href="/login"
                    onclick={() => (mobileMenuOpen = false)}>Log in</Button
                >
                <Button
                    href="/register"
                    onclick={() => (mobileMenuOpen = false)}>Get Started</Button
                >
            </div>
        </div>
    {/if}
</header>
