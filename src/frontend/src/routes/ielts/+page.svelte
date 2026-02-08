<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import {
        BookOpen,
        Headphones,
        Brain,
        TrendingUp,
        Trophy,
        ArrowRight,
    } from "lucide-svelte";
    import { fade, fly } from "svelte/transition";
    import { reveal } from "$lib/actions";

    const stats = [
        {
            label: "Vocabulary Learned",
            value: "1,240",
            icon: Brain,
            color: "text-emerald-500",
            bg: "bg-emerald-500/10",
        },
        {
            label: "Reading Score",
            value: "7.5",
            icon: BookOpen,
            color: "text-blue-500",
            bg: "bg-blue-500/10",
        },
        {
            label: "Listening Score",
            value: "8.0",
            icon: Headphones,
            color: "text-purple-500",
            bg: "bg-purple-500/10",
        },
    ];

    const recentExams = [
        {
            title: "Cambridge 18 Test 1",
            score: "34/40",
            date: "2 ngày trước",
            type: "Reading",
        },
        {
            title: "Official Guide Mock 2",
            score: "32/40",
            date: "5 ngày trước",
            type: "Listening",
        },
    ];
</script>

<main class="min-h-screen pt-28 pb-12 px-4 bg-muted/20">
    <div class="container mx-auto">
        <!-- Welcome Header -->
        <div class="mb-10" in:fade>
            <h1 class="text-3xl font-bold tracking-tight mb-2">
                Xin chào, Nguyễn Văn A! 👋
            </h1>
            <p class="text-muted-foreground italic">
                "Mục tiêu IELTS 8.0: Bạn đang hoàn thành 65% lộ trình học."
            </p>
        </div>

        <!-- Stats Grid -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
            {#each stats as stat, i}
                <div use:reveal={{ delay: i * 100 }}>
                    <Card.Root
                        class="border-none shadow-sm shadow-black/5 hover:shadow-md transition-shadow"
                    >
                        <Card.Content class="pt-6">
                            <div class="flex items-center justify-between mb-4">
                                <div
                                    class="w-12 h-12 rounded-2xl {stat.bg} {stat.color} flex items-center justify-center"
                                >
                                    <stat.icon class="h-6 w-6" />
                                </div>
                                <Button
                                    variant="ghost"
                                    size="icon"
                                    class="text-muted-foreground"
                                >
                                    <TrendingUp class="h-4 w-4" />
                                </Button>
                            </div>
                            <div class="space-y-1">
                                <p
                                    class="text-sm font-medium text-muted-foreground"
                                >
                                    {stat.label}
                                </p>
                                <p class="text-3xl font-bold tracking-tight">
                                    {stat.value}
                                </p>
                            </div>
                        </Card.Content>
                    </Card.Root>
                </div>
            {/each}
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <!-- Learning Paths -->
            <div class="lg:col-span-2 space-y-6">
                <h2 class="text-xl font-bold flex items-center gap-2">
                    <Trophy class="h-5 w-5 text-yellow-500" />
                    Lộ trình học hôm nay
                </h2>

                <div class="grid gap-4">
                    <div
                        use:reveal={{ delay: 100 }}
                        class="group bg-card border rounded-2xl p-5 flex items-center gap-5 hover:border-primary transition-all cursor-pointer shadow-sm shadow-black/5"
                    >
                        <div
                            class="w-14 h-14 rounded-xl bg-orange-500/10 text-orange-500 flex items-center justify-center shrink-0"
                        >
                            <BookOpen class="h-7 w-7" />
                        </div>
                        <div class="flex-1">
                            <h3
                                class="font-bold group-hover:text-primary transition-colors"
                            >
                                Reading: True/False/Not Given
                            </h3>
                            <p
                                class="text-sm text-muted-foreground mb-3 italic"
                            >
                                Mục tiêu: Hoàn thành Passage 2 (20 phút)
                            </p>
                            <div
                                class="h-2 w-full bg-muted rounded-full overflow-hidden"
                            >
                                <div
                                    class="h-full bg-orange-500 w-[40%] rounded-full"
                                ></div>
                            </div>
                        </div>
                        <Button
                            variant="ghost"
                            size="icon"
                            class="rounded-full"
                        >
                            <ArrowRight class="h-5 w-5" />
                        </Button>
                    </div>

                    <div
                        use:reveal={{ delay: 200 }}
                        class="group bg-card border rounded-2xl p-5 flex items-center gap-5 hover:border-primary transition-all cursor-pointer shadow-sm shadow-black/5"
                    >
                        <div
                            class="w-14 h-14 rounded-xl bg-blue-500/10 text-blue-500 flex items-center justify-center shrink-0"
                        >
                            <Headphones class="h-7 w-7" />
                        </div>
                        <div class="flex-1">
                            <h3
                                class="font-bold group-hover:text-primary transition-colors"
                            >
                                Listening: Multiple Choice (Section 3)
                            </h3>
                            <p
                                class="text-sm text-muted-foreground mb-3 italic"
                            >
                                Mục tiêu: Đạt ít nhất 8/10 câu đúng
                            </p>
                            <div
                                class="h-2 w-full bg-muted rounded-full overflow-hidden"
                            >
                                <div
                                    class="h-full bg-blue-500 w-[75%] rounded-full"
                                ></div>
                            </div>
                        </div>
                        <Button
                            variant="ghost"
                            size="icon"
                            class="rounded-full"
                        >
                            <ArrowRight class="h-5 w-5" />
                        </Button>
                    </div>
                </div>
            </div>

            <!-- Recent Activity -->
            <div class="space-y-6">
                <h2 class="text-xl font-bold">Lịch sử làm bài</h2>
                <div class="space-y-4">
                    {#each recentExams as exam}
                        <div
                            class="bg-card border rounded-xl p-4 flex justify-between items-center shadow-sm shadow-black/5"
                        >
                            <div>
                                <h4 class="font-bold text-sm mb-1">
                                    {exam.title}
                                </h4>
                                <div
                                    class="flex items-center gap-2 text-xs text-muted-foreground"
                                >
                                    <span
                                        class="font-bold text-primary uppercase"
                                        >{exam.type}</span
                                    >
                                    <span>•</span>
                                    <span>{exam.date}</span>
                                </div>
                            </div>
                            <div class="text-right">
                                <div class="text-lg font-bold text-emerald-500">
                                    {exam.score}
                                </div>
                                <div
                                    class="text-[10px] text-muted-foreground uppercase font-bold tracking-tighter"
                                >
                                    Kết quả
                                </div>
                            </div>
                        </div>
                    {/each}
                    <Button
                        variant="outline"
                        class="w-full text-xs font-bold uppercase tracking-widest h-10"
                        >Xem tất cả</Button
                    >
                </div>
            </div>
        </div>
    </div>
</main>
