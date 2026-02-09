<script>
    import { page } from "$app/state";
    import { flashcards } from "$lib/flashcards";
    import { Button } from "$lib/components/ui/button";
    import {
        ChevronLeft,
        ChevronRight,
        RotateCcw,
        Volume2,
        ArrowLeft,
    } from "lucide-svelte";
    import { fade, fly } from "svelte/transition";
    import { reveal } from "$lib/actions";

    const id = page.params.id;
    const topic = $derived($flashcards.find((t) => t.id === id));

    let currentIndex = $state(0);
    let isFlipped = $state(false);

    const currentCard = $derived(topic?.cards[currentIndex]);
    const totalCards = $derived(topic?.cards.length || 0);
    const progress = $derived(((currentIndex + 1) / totalCards) * 100);

    function nextCard() {
        if (currentIndex < totalCards - 1) {
            isFlipped = false;
            setTimeout(() => currentIndex++, 150);
        }
    }

    function prevCard() {
        if (currentIndex > 0) {
            isFlipped = false;
            setTimeout(() => currentIndex--, 150);
        }
    }

    function toggleFlip() {
        isFlipped = !isFlipped;
    }

    function restart() {
        currentIndex = 0;
        isFlipped = false;
    }

    function speak(text) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = "en-US";
        window.speechSynthesis.speak(utterance);
    }
</script>

<main
    class="min-h-screen pt-24 pb-12 px-4 bg-slate-50 dark:bg-zinc-950 overflow-hidden"
>
    <div class="container mx-auto max-w-4xl h-full flex flex-col items-center">
        <!-- Header -->
        <div class="w-full flex items-center justify-between mb-8" use:reveal>
            <Button
                variant="ghost"
                onclick={() => window.history.back()}
                class="gap-2"
            >
                <ArrowLeft class="h-4 w-4" /> Quay lại
            </Button>
            <div class="text-center">
                <h1 class="text-2xl font-black">
                    {topic?.topic || "Flashcards"}
                </h1>
                <p
                    class="text-sm text-muted-foreground font-bold tracking-widest uppercase"
                >
                    Card {currentIndex + 1} of {totalCards}
                </p>
            </div>
            <Button
                variant="ghost"
                size="icon"
                onclick={restart}
                title="Restart"
            >
                <RotateCcw class="h-4 w-4" />
            </Button>
        </div>

        {#if topic && topic.cards.length > 0}
            <!-- Progress Bar -->
            <div
                class="w-full h-1.5 bg-muted rounded-full mb-12 overflow-hidden shadow-inner"
            >
                <div
                    class="h-full bg-primary transition-all duration-500 ease-out"
                    style="width: {progress}%"
                ></div>
            </div>

            <!-- Card Container -->
            <div
                class="relative w-full max-w-2xl aspect-[3/2] perspective-1000 group"
            >
                <!-- Flip Hint -->
                <div
                    class="absolute -top-10 left-1/2 -translate-x-1/2 opacity-0 group-hover:opacity-100 transition-opacity text-xs font-bold text-muted-foreground uppercase tracking-widest pointer-events-none"
                >
                    Click card to flip
                </div>

                <button
                    class="w-full h-full relative transition-all duration-700 preserve-3d cursor-pointer focus:outline-none"
                    class:rotate-y-180={isFlipped}
                    onclick={toggleFlip}
                >
                    <!-- Front -->
                    <div
                        class="absolute inset-0 backface-hidden bg-card border-2 border-primary/10 shadow-2xl rounded-3xl flex flex-col items-center justify-center p-12 text-center group-hover:border-primary/30 transition-colors overflow-hidden"
                    >
                        <div
                            class="absolute top-0 left-0 w-full h-2 bg-primary"
                        ></div>
                        <div class="space-y-6">
                            <h2 class="text-5xl font-black tracking-tight">
                                {currentCard.word}
                            </h2>
                            <Button
                                variant="secondary"
                                size="icon"
                                class="rounded-full hover:scale-110 active:scale-95 transition-all"
                                onclick={(e) => {
                                    e.stopPropagation();
                                    speak(currentCard.word);
                                }}
                            >
                                <Volume2 class="h-5 w-5" />
                            </Button>
                        </div>
                        <div
                            class="mt-12 text-xs font-black text-muted-foreground uppercase tracking-[0.2em] opacity-40"
                        >
                            Front
                        </div>
                    </div>

                    <!-- Back -->
                    <div
                        class="absolute inset-0 backface-hidden rotate-y-180 bg-card border-2 border-primary/10 shadow-2xl rounded-3xl flex flex-col items-center justify-center p-12 text-center group-hover:border-primary/30 transition-colors overflow-hidden"
                    >
                        <div
                            class="absolute top-0 left-0 w-full h-2 bg-emerald-500"
                        ></div>
                        <div class="space-y-8 w-full">
                            <div class="space-y-2">
                                <span
                                    class="text-[10px] font-black uppercase tracking-widest text-emerald-500 bg-emerald-500/10 px-2 py-0.5 rounded"
                                    >Definition</span
                                >
                                <p class="text-2xl font-medium leading-relaxed">
                                    {currentCard.definition}
                                </p>
                            </div>

                            {#if currentCard.example}
                                <div class="space-y-2">
                                    <span
                                        class="text-[10px] font-black uppercase tracking-widest text-primary bg-primary/10 px-2 py-0.5 rounded"
                                        >Example</span
                                    >
                                    <p
                                        class="text-lg italic text-muted-foreground"
                                    >
                                        "{currentCard.example}"
                                    </p>
                                </div>
                            {/if}
                        </div>
                        <div
                            class="mt-12 text-xs font-black text-muted-foreground uppercase tracking-[0.2em] opacity-40"
                        >
                            Back
                        </div>
                    </div>
                </button>
            </div>

            <!-- Controls -->
            <div class="flex items-center gap-8 mt-16 scale-110">
                <Button
                    variant="outline"
                    size="icon"
                    class="h-14 w-14 rounded-full shadow-lg hover:bg-primary/5 active:scale-90 transition-all"
                    onclick={prevCard}
                    disabled={currentIndex === 0}
                >
                    <ChevronLeft class="h-8 w-8" />
                </Button>

                <div class="flex flex-col items-center gap-1">
                    <span class="text-sm font-bold opacity-50"
                        >Space to flip</span
                    >
                    <div class="flex gap-2">
                        <kbd
                            class="px-2 py-1 bg-muted rounded text-[10px] font-bold border shadow-sm"
                            >← Prev</kbd
                        >
                        <kbd
                            class="px-2 py-1 bg-muted rounded text-[10px] font-bold border shadow-sm"
                            >Next →</kbd
                        >
                    </div>
                </div>

                <Button
                    variant="default"
                    size="icon"
                    class="h-14 w-14 rounded-full shadow-xl hover:scale-105 active:scale-95 transition-all"
                    onclick={nextCard}
                    disabled={currentIndex === totalCards - 1}
                >
                    <ChevronRight class="h-8 w-8" />
                </Button>
            </div>
        {/if}
    </div>
</main>

<style>
    .perspective-1000 {
        perspective: 1000px;
    }
    .preserve-3d {
        transform-style: preserve-3d;
    }
    .backface-hidden {
        backface-visibility: hidden;
    }
    .rotate-y-180 {
        transform: rotateY(180deg);
    }
</style>
