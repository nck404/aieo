<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { Input } from "$lib/components/ui/input";
    import { Badge } from "$lib/components/ui/badge";
    import * as Tabs from "$lib/components/ui/tabs";
    import { Separator } from "$lib/components/ui/separator";
    import {
        Search,
        Filter,
        BookOpen,
        Clock,
        BarChart,
        ChevronRight,
    } from "lucide-svelte";
    import { fade, fly } from "svelte/transition";
    import { reveal } from "$lib/actions";
    import { user } from "$lib/auth";
    import { Plus } from "lucide-svelte";

    import { onMount } from "svelte";

    let lessons = $state([]);
    let loading = $state(true);

    const categories = [
        "All",
        "Science & Tech",
        "Nature",
        "Society",
        "Art",
        "Economy",
    ];
    const types = [
        "All",
        "True/False/Not Given",
        "Matching Headings",
        "Multiple Choice",
        "Summary Completion",
    ];

    let activeCategory = $state("All");
    let searchQuery = $state("");

    import { PUBLIC_API_URL } from "$env/static/public";
    async function fetchLessons() {
        try {
            const res = await fetch(`${PUBLIC_API_URL}/ielts/reading`);
            lessons = await res.json();
        } catch (e) {
            console.error(e);
        } finally {
            loading = false;
        }
    }

    onMount(fetchLessons);

    let filteredLessons = $derived(
        lessons.filter((l) => {
            const matchesCategory =
                activeCategory === "All" || l.category === activeCategory;
            const matchesSearch =
                l.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
                (l.topic &&
                    l.topic.toLowerCase().includes(searchQuery.toLowerCase()));
            return matchesCategory && matchesSearch;
        }),
    );
</script>

<main class="min-h-screen pt-28 pb-12 px-4">
    <div class="container mx-auto">
        <!-- Header -->
        <div
            use:reveal
            class="mb-12 flex flex-col md:flex-row md:items-end justify-between gap-6"
        >
            <div class="space-y-2">
                <h1 class="text-4xl font-extrabold tracking-tight">
                    Thư viện Reading
                </h1>
                <p class="text-muted-foreground text-lg">
                    Hệ thống bài học đa dạng được tối ưu cho kỳ thi IELTS.
                </p>
                {#if $user && $user.is_admin}
                    <div class="pt-4">
                        <Button
                            variant="outline"
                            size="sm"
                            onclick={() =>
                                (window.location.href = "/admin/ielts")}
                            class="gap-2"
                        >
                            <Plus class="h-4 w-4" /> Admin Room
                        </Button>
                    </div>
                {/if}
            </div>

            <div class="relative w-full max-w-sm">
                <Search
                    class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground"
                />
                <Input
                    placeholder="Tìm kiếm bài học, chủ đề..."
                    class="pl-10 h-11 border-none bg-muted shadow-sm focus-visible:ring-1"
                    bind:value={searchQuery}
                />
            </div>
        </div>

        <!-- Filters -->
        <div class="mb-10 flex flex-col gap-6">
            <div class="flex flex-wrap gap-2">
                {#each categories as category}
                    <Button
                        variant={activeCategory === category
                            ? "default"
                            : "secondary"}
                        size="sm"
                        onclick={() => (activeCategory = category)}
                        class="rounded-full px-4 font-semibold"
                    >
                        {category}
                    </Button>
                {/each}
            </div>

            <div
                class="flex items-center gap-4 text-sm font-semibold text-muted-foreground border-b pb-4"
            >
                <span class="flex items-center gap-1"
                    ><Filter class="h-4 w-4" /> Dạng bài:</span
                >
                <select
                    class="bg-transparent outline-none focus:text-primary transition-colors cursor-pointer"
                >
                    {#each types as type}
                        <option value={type}>{type}</option>
                    {/each}
                </select>

                <Separator orientation="vertical" class="h-4 mx-2" />

                <span class="flex items-center gap-1">Sắp xếp theo:</span>
                <select
                    class="bg-transparent outline-none focus:text-primary transition-colors cursor-pointer"
                >
                    <option>Mới nhất</option>
                    <option>Độ khó tăng dần</option>
                    <option>Độ khó giảm dần</option>
                </select>
            </div>
        </div>

        <!-- Lesson Grid -->
        <div
            class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-8"
        >
            {#each filteredLessons as lesson, i (lesson.id)}
                <div
                    use:reveal={{ delay: (i % 4) * 100 }}
                    class="group flex flex-col bg-card rounded-2xl overflow-hidden shadow-sm hover:shadow-2xl transition-all duration-500 border relative"
                >
                    <div class="aspect-[16/10] overflow-hidden relative">
                        <img
                            src={lesson.image_url ||
                                "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?q=80&w=1000&auto=format&fit=crop"}
                            alt={lesson.title}
                            class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700"
                        />
                        <div class="absolute top-3 left-3 flex gap-2">
                            <Badge
                                variant="secondary"
                                class="bg-black/50 text-white backdrop-blur-md border-none"
                                >{lesson.category}</Badge
                            >
                        </div>
                        <div
                            class="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent opacity-0 group-hover:opacity-100 transition-opacity flex items-end p-4"
                        >
                            <Button
                                variant="secondary"
                                class="w-full font-bold"
                                onclick={() =>
                                    (window.location.href = `/reading/${lesson.id}`)}
                                >Bắt đầu học</Button
                            >
                        </div>
                    </div>

                    <div class="p-5 flex-1 flex flex-col">
                        <div class="flex items-center justify-between mb-2">
                            <span
                                class="text-[10px] font-bold uppercase tracking-widest text-primary"
                                >{lesson.type || "Reading"}</span
                            >
                            <div
                                class="flex items-center gap-1 text-xs text-muted-foreground font-medium"
                            >
                                <Clock class="h-3 w-3" />
                                {lesson.time_limit} min
                            </div>
                        </div>

                        <h3
                            class="text-lg font-bold mb-3 leading-snug group-hover:text-primary transition-colors line-clamp-2"
                        >
                            {lesson.title}
                        </h3>

                        <div
                            class="mt-auto pt-4 border-t flex items-center justify-between"
                        >
                            <div class="flex items-center gap-1">
                                <span class="text-xs font-semibold"
                                    >Chủ đề:</span
                                >
                                <Badge variant="outline" class="text-[10px]"
                                    >{lesson.topic}</Badge
                                >
                            </div>
                            <div
                                class="flex items-center gap-1 {lesson.difficulty ===
                                'Hard'
                                    ? 'text-red-500'
                                    : lesson.difficulty === 'Medium'
                                      ? 'text-yellow-600'
                                      : 'text-emerald-600'}"
                            >
                                <BarChart class="h-3 w-3 fill-current" />
                                <span class="text-[10px] font-bold"
                                    >{lesson.difficulty}</span
                                >
                            </div>
                        </div>
                    </div>
                </div>
            {/each}
        </div>

        {#if filteredLessons.length === 0}
            <div class="py-32 text-center space-y-4">
                <div
                    class="w-20 h-20 bg-muted rounded-full flex items-center justify-center mx-auto text-muted-foreground"
                >
                    <Search class="h-10 w-10" />
                </div>
                <h3 class="text-xl font-bold">Không tìm thấy bài học nào</h3>
                <p class="text-muted-foreground">
                    Hãy thử thay đổi từ khóa hoặc bộ lọc của bạn.
                </p>
                <Button
                    variant="outline"
                    onclick={() => {
                        searchQuery = "";
                        activeCategory = "All";
                    }}>Xóa tất cả bộ lọc</Button
                >
            </div>
        {/if}
    </div>
</main>
