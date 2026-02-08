<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { Badge } from "$lib/components/ui/badge";
    import { Headphones, Play, Clock, BarChart, Search } from "lucide-svelte";
    import { reveal } from "$lib/actions";

    const lessons = [
        {
            id: 1,
            title: "Global Warming Discussion",
            type: "Multiple Choice",
            duration: "12:45",
            difficulty: "Medium",
            topic: "Environment",
        },
        {
            id: 2,
            title: "Campus Orientation Talk",
            type: "Map/Diagram Labeling",
            duration: "08:20",
            difficulty: "Easy",
            topic: "Education",
        },
    ];
</script>

<main class="min-h-screen pt-28 pb-12 px-4">
    <div class="container mx-auto">
        <div class="mb-12" use:reveal>
            <h1 class="text-4xl font-extrabold tracking-tight mb-2">
                Thư viện Listening
            </h1>
            <p class="text-muted-foreground text-lg">
                Luyện tập kỹ năng nghe với audio chất lượng cao.
            </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {#each lessons as lesson}
                <Card.Root
                    class="overflow-hidden hover:shadow-lg transition-shadow border-none bg-card/50 backdrop-blur-sm"
                >
                    <Card.Header class="pb-2">
                        <div class="flex justify-between items-start mb-2">
                            <Badge variant="outline">{lesson.topic}</Badge>
                            <div
                                class="flex items-center gap-1 text-xs text-muted-foreground font-medium"
                            >
                                <Clock class="h-3 w-3" />
                                {lesson.duration}
                            </div>
                        </div>
                        <Card.Title class="text-xl font-bold"
                            >{lesson.title}</Card.Title
                        >
                        <Card.Description>{lesson.type}</Card.Description>
                    </Card.Header>
                    <Card.Content>
                        <div
                            class="flex items-center gap-1 {lesson.difficulty ===
                            'Hard'
                                ? 'text-red-500'
                                : 'text-emerald-500'} text-xs font-bold uppercase tracking-wider"
                        >
                            <BarChart class="h-3 w-3" />
                            {lesson.difficulty}
                        </div>
                    </Card.Content>
                    <Card.Footer>
                        <Button class="w-full font-bold">
                            <Play
                                class="mr-2 h-4 w-4 fill-current transition-transform group-hover:scale-110"
                            />
                            Nghe ngay
                        </Button>
                    </Card.Footer>
                </Card.Root>
            {/each}
        </div>
    </div>
</main>
