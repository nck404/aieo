<script>
    import { fade, scale } from "svelte/transition";
    import { X, Volume2, Globe, Book } from "lucide-svelte";
    import { Button } from "$lib/components/ui/button";

    let { isOpen = $bindable(false), word = "" } = $props();

    let loading = $state(false);
    let error = $state(null);
    let result = $state(null);

    $effect(() => {
        if (isOpen && word) {
            fetchData();
        }
    });

    async function fetchData() {
        loading = true;
        error = null;
        result = null;

        try {
            // 1. Get Translation from Google Translate (Public API gtx)
            const transRes = await fetch(
                `https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=vi&dt=t&q=${encodeURIComponent(word)}`,
            );
            if (!transRes.ok) throw new Error("Translation failed");
            const transData = await transRes.json();
            const translation = transData[0][0][0];

            // 2. Get Dictionary Info (Pronunciation, meanings)
            const dictRes = await fetch(
                `https://api.dictionaryapi.dev/api/v2/entries/en/${encodeURIComponent(word)}`,
            );
            let dictData = null;
            if (dictRes.ok) {
                const data = await dictRes.json();
                dictData = data[0];
            }

            result = {
                word,
                translation,
                phonetic:
                    dictData?.phonetic ||
                    dictData?.phonetics?.find((p) => p.text)?.text ||
                    "",
                audio:
                    dictData?.phonetics?.find(
                        (p) => p.audio && p.audio.length > 0,
                    )?.audio || "",
                meanings: dictData?.meanings || [],
            };
        } catch (err) {
            console.error(err);
            error = "Không thể tìm thấy kết quả hoặc lỗi kết nối.";
        } finally {
            loading = false;
        }
    }

    function playAudio() {
        if (result?.audio) {
            new Audio(result.audio)
                .play()
                .catch((e) => console.error("Audio play failed:", e));
        }
    }

    function close() {
        isOpen = false;
    }
</script>

{#if isOpen}
    <!-- svelte-ignore a11y_click_events_have_key_events -->
    <!-- svelte-ignore a11y_no_static_element_interactions -->
    <div
        class="fixed inset-0 z-[1000] bg-background/40 backdrop-blur-sm transition-all"
        onclick={close}
        transition:fade={{ duration: 200 }}
    ></div>

    <div
        class="fixed left-1/2 top-1/2 z-[1001] w-full max-w-md -translate-x-1/2 -translate-y-1/2 px-4 outline-none"
        transition:scale={{ duration: 300, start: 0.95, opacity: 0 }}
    >
        <div
            class="overflow-hidden rounded-2xl border bg-card/90 shadow-2xl backdrop-blur-xl ring-1 ring-border/50"
        >
            <!-- Header -->
            <div
                class="flex items-center justify-between border-b border-border/50 bg-muted/30 p-4"
            >
                <div class="flex items-center gap-2">
                    <div
                        class="flex h-8 w-8 items-center justify-center rounded-lg bg-primary text-primary-foreground shadow-sm"
                    >
                        <Book size={18} />
                    </div>
                    <span class="text-sm font-bold tracking-tight"
                        >Dictionary Lookup</span
                    >
                </div>
                <button
                    class="rounded-full p-1.5 hover:bg-muted transition-all active:scale-95"
                    onclick={close}
                >
                    <X size={18} />
                </button>
            </div>

            <!-- Content -->
            <div class="max-h-[60vh] overflow-y-auto p-6 scrollbar-thin">
                {#if loading}
                    <div
                        class="flex flex-col items-center justify-center py-12 gap-4"
                    >
                        <div class="relative">
                            <div
                                class="h-10 w-10 animate-spin rounded-full border-2 border-primary border-t-transparent"
                            ></div>
                            <div
                                class="absolute inset-0 h-10 w-10 animate-ping rounded-full border-2 border-primary/20"
                            ></div>
                        </div>
                        <p
                            class="text-sm font-medium text-muted-foreground animate-pulse"
                        >
                            Tìm kiếm trong kho dữ liệu...
                        </p>
                    </div>
                {:else if error}
                    <div class="py-10 text-center space-y-3">
                        <div
                            class="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-destructive/10 text-destructive"
                        >
                            <X size={24} />
                        </div>
                        <p class="text-sm font-medium text-muted-foreground">
                            {error}
                        </p>
                    </div>
                {:else if result}
                    <div class="space-y-6">
                        <!-- Main Header -->
                        <div class="space-y-3">
                            <div class="flex items-start justify-between">
                                <div class="space-y-1">
                                    <h3
                                        class="text-4xl font-black tracking-tighter text-foreground"
                                    >
                                        {result.word}
                                    </h3>
                                    {#if result.phonetic}
                                        <p
                                            class="text-sm font-medium text-primary font-mono bg-primary/5 px-2 py-0.5 rounded-md inline-block"
                                        >
                                            {result.phonetic}
                                        </p>
                                    {/if}
                                </div>
                                {#if result.audio}
                                    <Button
                                        variant="secondary"
                                        size="icon"
                                        class="rounded-full h-12 w-12 shadow-md hover:scale-105 transition-transform"
                                        onclick={playAudio}
                                    >
                                        <Volume2 size={24} />
                                    </Button>
                                {/if}
                            </div>

                            <!-- Translation Box -->
                            <div
                                class="group relative overflow-hidden rounded-2xl bg-gradient-to-br from-primary/10 via-primary/5 to-transparent p-5 border border-primary/20 shadow-inner"
                            >
                                <div
                                    class="flex items-center gap-2 text-[10px] font-bold uppercase tracking-[0.2em] text-primary/60 mb-2"
                                >
                                    <Globe size={12} />
                                    Google Translation
                                </div>
                                <p
                                    class="text-2xl font-bold tracking-tight text-foreground/90 leading-tight"
                                >
                                    {result.translation}
                                </p>
                            </div>
                        </div>

                        <!-- Meanings if available -->
                        {#if result.meanings.length > 0}
                            <div class="space-y-5 pt-2">
                                {#each result.meanings.slice(0, 2) as meaning}
                                    <div class="space-y-3">
                                        <div class="flex items-center gap-2">
                                            <span
                                                class="text-[10px] font-black uppercase tracking-widest text-muted-foreground/50"
                                                >{meaning.partOfSpeech}</span
                                            >
                                            <div
                                                class="h-px flex-1 bg-border/30"
                                            ></div>
                                        </div>
                                        <div class="space-y-4">
                                            {#each meaning.definitions.slice(0, 1) as def}
                                                <div class="relative pl-5">
                                                    <div
                                                        class="absolute left-0 top-2 h-1.5 w-1.5 rounded-full bg-primary/40"
                                                    ></div>
                                                    <p
                                                        class="text-sm leading-relaxed text-foreground/80 font-medium"
                                                    >
                                                        {def.definition}
                                                    </p>
                                                    {#if def.example}
                                                        <p
                                                            class="mt-2 rounded-lg bg-muted/40 p-3 text-xs italic text-muted-foreground border-l-2 border-primary/20"
                                                        >
                                                            "{def.example}"
                                                        </p>
                                                    {/if}
                                                </div>
                                            {/each}
                                        </div>
                                    </div>
                                {/each}
                            </div>
                        {/if}
                    </div>
                {/if}
            </div>

            <!-- Footer -->
            <div class="border-t border-border/30 bg-muted/20 px-6 py-4">
                <Button
                    class="w-full rounded-xl font-bold shadow-lg shadow-primary/20"
                    onclick={close}>Đã hiểu</Button
                >
            </div>
        </div>
    </div>
{/if}

<style>
    .scrollbar-thin::-webkit-scrollbar {
        width: 4px;
    }
    .scrollbar-thin::-webkit-scrollbar-thumb {
        background: hsl(var(--muted));
        border-radius: 10px;
    }
</style>
