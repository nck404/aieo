<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { user } from "$lib/auth";
    import { onMount } from "svelte";
    import {
        BookOpen,
        Headphones,
        Brain,
        TrendingUp,
        Trophy,
        ArrowRight,
        Activity,
    } from "lucide-svelte";
    import { fade, fly } from "svelte/transition";
    import { reveal } from "$lib/actions";
    import { PUBLIC_API_URL } from "$env/static/public";

    import { goto } from "$app/navigation";

    let assessment = $state(null);
    let loading = $state(true);

    onMount(async () => {
        try {
            const token = localStorage.getItem("auth_token");
            const res = await fetch(`${PUBLIC_API_URL}/assessment/me`, {
                headers: {
                    Authorization: `Bearer ${token}`,
                },
            });
            if (res.ok) {
                assessment = await res.json();
            } else if (res.status === 404) {
                // Force redirect if not taken
                goto("/ielts");
            }
        } catch (error) {
            console.error("Failed to load assessment", error);
        } finally {
            loading = false;
        }
    });

    // Computed stats based on assessment or defaults
    let stats = $derived([
        {
            label: "Reading Score",
            value: assessment?.scores?.reading?.toFixed(1) || "N/A",
            icon: BookOpen,
            color: "text-blue-500",
            bg: "bg-blue-500/10",
        },
        {
            label: "Listening Score",
            value: assessment?.scores?.listening?.toFixed(1) || "N/A",
            icon: Headphones,
            color: "text-purple-500",
            bg: "bg-purple-500/10",
        },
        {
            label: "Target Score",
            value: assessment?.target_score?.toFixed(1) || "N/A",
            icon: Trophy, // Changed icon for Target
            color: "text-amber-500",
            bg: "bg-amber-500/10",
        },
    ]);
</script>

<main class="min-h-screen pt-28 pb-12 px-4 bg-muted/20">
    <div class="container mx-auto">
        <!-- Welcome Header -->
        <div class="mb-10" in:fade>
            <h1 class="text-3xl font-bold tracking-tight mb-2">
                Xin chào, {$user?.username || "Học viên"}! 👋
            </h1>
            {#if assessment?.target_score}
                <p class="text-muted-foreground italic">
                    "Mục tiêu IELTS {assessment.target_score}: {assessment.evaluation_text
                        ? assessment.evaluation_text.split(".")[0] + "..."
                        : "Cố gắng lên!"}"
                </p>
            {:else}
                <p class="text-muted-foreground italic">
                    "Hãy làm bài đánh giá đầu vào để nhận lộ trình cá nhân hóa."
                </p>
                <Button href="/ielts" class="mt-4" variant="outline">
                    Làm bài đánh giá ngay <ArrowRight class="ml-2 h-4 w-4" />
                </Button>
            {/if}
        </div>

        {#if loading}
            <div class="flex justify-center p-12">
                <span class="loading loading-spinner loading-lg"></span>
            </div>
        {:else if assessment}
            <!-- Evaluation Section -->
            <div class="mb-12" in:fly={{ y: 20, delay: 100 }}>
                <Card.Root class="border-primary/20 bg-primary/5 shadow-md">
                    <Card.Header>
                        <Card.Title class="flex items-center gap-2">
                            <Activity class="h-5 w-5 text-primary" />
                            Đánh giá năng lực & Lộ trình
                        </Card.Title>
                    </Card.Header>
                    <Card.Content>
                        <p class="text-lg leading-relaxed text-foreground/80">
                            {assessment.evaluation_text}
                        </p>
                        <div
                            class="mt-4 flex gap-4 text-sm text-muted-foreground"
                        >
                            <div class="flex items-center gap-1">
                                <span class="font-bold">Thời gian học:</span>
                                {assessment.study_time_daily}h/ngày
                            </div>
                            {#if assessment.has_taken_exam}
                                <div class="flex items-center gap-1">
                                    <span class="font-bold">Đã thi tại:</span>
                                    {assessment.exam_center}
                                </div>
                            {/if}
                        </div>
                    </Card.Content>
                </Card.Root>
            </div>

            <!-- Stats Grid -->
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
                {#each stats as stat, i}
                    <div use:reveal={{ delay: i * 100 + 200 }}>
                        <Card.Root
                            class="border-none shadow-sm shadow-black/5 hover:shadow-md transition-shadow"
                        >
                            <Card.Content class="pt-6">
                                <div
                                    class="flex items-center justify-between mb-4"
                                >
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
                                    <p
                                        class="text-3xl font-bold tracking-tight"
                                    >
                                        {stat.value}
                                    </p>
                                </div>
                            </Card.Content>
                        </Card.Root>
                    </div>
                {/each}
            </div>
        {:else}
            <!-- Empty State -->
            <div
                class="text-center py-12 bg-card rounded-xl border border-dashed"
            >
                <p class="text-muted-foreground mb-4">
                    Chưa có dữ liệu đánh giá.
                </p>
                <Button href="/ielts">Bắt đầu ngay</Button>
            </div>
        {/if}
    </div>
</main>
