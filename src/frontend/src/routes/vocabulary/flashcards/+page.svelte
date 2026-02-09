<script>
    import { flashcards } from "$lib/flashcards";
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { BookOpen, Layers, ChevronRight, Sparkles } from "lucide-svelte";
    import { reveal } from "$lib/actions";
</script>

<main class="min-h-screen pt-28 pb-12 px-4">
    <div class="container mx-auto max-w-5xl">
        <header class="mb-12" use:reveal>
            <div class="flex items-center gap-3 mb-4">
                <div class="p-2 bg-primary/10 rounded-xl text-primary">
                    <Layers class="h-6 w-6" />
                </div>
                <h1 class="text-4xl font-black tracking-tight">
                    Vocabulary Flashcards
                </h1>
            </div>
            <p class="text-muted-foreground text-lg max-w-2xl">
                Luyện tập từ vựng theo chủ đề với phương pháp Flashcards giúp
                ghi nhớ lâu hơn.
            </p>
        </header>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {#each $flashcards as topic}
                <a
                    href="/vocabulary/flashcards/{topic.id}"
                    class="group block h-full"
                >
                    <Card.Root
                        class="h-full overflow-hidden hover:shadow-2xl hover:border-primary/50 transition-all duration-500 bg-card/50 backdrop-blur-sm relative group"
                    >
                        <Card.Header>
                            <div class="flex justify-between items-start mb-4">
                                <div
                                    class="w-12 h-12 bg-primary/10 rounded-2xl flex items-center justify-center text-primary group-hover:bg-primary group-hover:text-primary-foreground transition-colors duration-500"
                                >
                                    <BookOpen class="h-6 w-6" />
                                </div>
                                <span
                                    class="bg-muted px-2.5 py-1 rounded-lg text-xs font-bold uppercase tracking-widest"
                                >
                                    {topic.cards.length} Cards
                                </span>
                            </div>
                            <Card.Title
                                class="text-2xl font-black group-hover:text-primary transition-colors"
                                >{topic.topic}</Card.Title
                            >
                            <Card.Description class="line-clamp-2">
                                Học từ vựng chuyên sâu về chủ đề {topic.topic}.
                            </Card.Description>
                        </Card.Header>
                        <Card.Footer
                            class="flex justify-between items-center pt-4 border-t border-primary/5"
                        >
                            <span
                                class="text-xs font-bold text-muted-foreground uppercase tracking-widest group-hover:text-primary transition-colors"
                                >Start Learning</span
                            >
                            <ChevronRight
                                class="h-5 w-5 text-muted-foreground group-hover:text-primary group-hover:translate-x-1 transition-all"
                            />
                        </Card.Footer>

                        <!-- Decorative background element -->
                        <div
                            class="absolute -bottom-6 -right-6 w-24 h-24 bg-primary/5 rounded-full blur-3xl group-hover:bg-primary/20 transition-colors"
                        ></div>
                    </Card.Root>
                </a>
            {/each}

            <Card.Root
                class="h-full border-2 border-dashed border-muted flex flex-col items-center justify-center p-8 gap-4 text-muted-foreground hover:border-primary/30 hover:text-primary transition-all group cursor-pointer bg-transparent"
            >
                <div
                    class="w-16 h-16 rounded-full bg-muted/30 flex items-center justify-center group-hover:bg-primary/10 transition-colors"
                >
                    <Sparkles
                        class="h-8 w-8 transition-transform group-hover:rotate-12"
                    />
                </div>
                <div class="text-center">
                    <p class="font-black text-lg">Suggest a Topic</p>
                    <p class="text-sm opacity-70">
                        Tell us what topics you want to learn next.
                    </p>
                </div>
            </Card.Root>
        </div>
    </div>
</main>
