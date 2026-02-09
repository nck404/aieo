<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { Input } from "$lib/components/ui/input";
    import { Label } from "$lib/components/ui/label";
    import { Checkbox } from "$lib/components/ui/checkbox";
    import {
        ArrowRight,
        Check,
        Trophy,
        Clock,
        GraduationCap,
        MapPin,
    } from "lucide-svelte";
    import { fade, fly, slide } from "svelte/transition";
    import { goto } from "$app/navigation";
    import { PUBLIC_API_URL } from "$env/static/public";
    import { onMount } from "svelte";

    let step = $state(1);
    let loading = $state(false);

    // Form Data
    let hasTakenExam = $state(false);
    let examCenter = $state("");
    let scores = $state({
        speaking: "",
        reading: "",
        listening: "",
        writing: "",
    });
    let targetScore = $state("");
    let studyTime = $state("");
    let goal = $state("");

    onMount(async () => {
        const token = localStorage.getItem("auth_token");
        if (!token) return; // Let layout handle auth check

        try {
            const res = await fetch(`${PUBLIC_API_URL}/assessment/me`, {
                headers: { Authorization: `Bearer ${token}` },
            });
            if (res.ok) {
                // Assessment exists, redirect to dashboard
                goto("/user");
            }
        } catch (e) {
            console.log("No previous assessment found");
        }
    });

    async function handleSubmit() {
        loading = true;
        try {
            const token = localStorage.getItem("auth_token");
            const data = {
                has_taken_exam: hasTakenExam,
                exam_center: examCenter,
                speaking_score: scores.speaking || 0,
                reading_score: scores.reading || 0,
                listening_score: scores.listening || 0,
                writing_score: scores.writing || 0,
                target_score: targetScore,
                study_time_daily: studyTime,
                goal: goal,
            };

            const res = await fetch(`${PUBLIC_API_URL}/assessment/submit`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    Authorization: `Bearer ${token}`,
                },
                body: JSON.stringify(data),
            });

            if (res.ok) {
                const result = await res.json();
                // Redirect to dashboard
                goto("/user");
            } else {
                console.error("Submission failed");
            }
        } catch (error) {
            console.error("Error submitting form", error);
        } finally {
            loading = false;
        }
    }

    function nextStep() {
        if (step === 1 && !hasTakenExam) {
            step = 3; // Skip score entry if never taken
        } else {
            step += 1;
        }
    }

    function prevStep() {
        if (step === 3 && !hasTakenExam) {
            step = 1;
        } else {
            step -= 1;
        }
    }
</script>

<main
    class="min-h-screen flex items-center justify-center pt-20 pb-12 px-4 bg-muted/20"
>
    <div class="w-full max-w-2xl" in:fly={{ y: 20, duration: 500 }}>
        <div class="text-center mb-8">
            <h1 class="text-3xl font-bold tracking-tight mb-2">
                Khảo sát năng lực đầu vào
            </h1>
            <p class="text-muted-foreground">
                Giúp AIEO hiểu rõ trình độ của bạn để cá nhân hóa lộ trình học.
            </p>
        </div>

        <Card.Root class="border-none shadow-xl overflow-hidden">
            <div class="h-2 bg-muted w-full">
                <div
                    class="h-full bg-primary transition-all duration-500 ease-out"
                    style="width: {(step / 3) * 100}%"
                ></div>
            </div>

            <Card.Content class="p-8">
                {#if step === 1}
                    <div class="space-y-6" in:fade>
                        <div class="text-center space-y-2">
                            <div
                                class="w-16 h-16 bg-primary/10 text-primary rounded-full flex items-center justify-center mx-auto mb-4"
                            >
                                <GraduationCap class="h-8 w-8" />
                            </div>
                            <h2 class="text-2xl font-bold">
                                Bạn đã từng thi IELTS chưa?
                            </h2>
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mt-8">
                            <button
                                class="p-6 border-2 rounded-xl hover:border-primary hover:bg-primary/5 transition-all text-left space-y-2 {hasTakenExam ===
                                true
                                    ? 'border-primary bg-primary/5 ring-1 ring-primary'
                                    : 'border-muted'}"
                                onclick={() => (hasTakenExam = true)}
                            >
                                <span class="font-bold block text-lg"
                                    >Đã từng thi</span
                                >
                                <span class="text-muted-foreground text-sm"
                                    >Tôi đã có kết quả thi chính thức từ IDP/BC.</span
                                >
                            </button>

                            <button
                                class="p-6 border-2 rounded-xl hover:border-primary hover:bg-primary/5 transition-all text-left space-y-2 {hasTakenExam ===
                                false
                                    ? 'border-primary bg-primary/5 ring-1 ring-primary'
                                    : 'border-muted'}"
                                onclick={() => (hasTakenExam = false)}
                            >
                                <span class="font-bold block text-lg"
                                    >Chưa từng thi</span
                                >
                                <span class="text-muted-foreground text-sm"
                                    >Tôi mới bắt đầu hoặc chỉ làm bài thi thử.</span
                                >
                            </button>
                        </div>
                    </div>
                {:else if step === 2}
                    <div class="space-y-6" in:fly={{ x: 20 }}>
                        <div class="text-center mb-6">
                            <h2 class="text-2xl font-bold">
                                Kết quả thi gần nhất
                            </h2>
                            <p class="text-muted-foreground">
                                Nhập điểm số thành phần của bạn.
                            </p>
                        </div>

                        <div class="grid grid-cols-2 gap-4">
                            <div class="space-y-2">
                                <Label>Reading</Label>
                                <Input
                                    type="number"
                                    step="0.5"
                                    bind:value={scores.reading}
                                    placeholder="Examples: 6.5"
                                />
                            </div>
                            <div class="space-y-2">
                                <Label>Listening</Label>
                                <Input
                                    type="number"
                                    step="0.5"
                                    bind:value={scores.listening}
                                    placeholder="Examples: 6.0"
                                />
                            </div>
                            <div class="space-y-2">
                                <Label>Speaking</Label>
                                <Input
                                    type="number"
                                    step="0.5"
                                    bind:value={scores.speaking}
                                    placeholder="Examples: 5.5"
                                />
                            </div>
                            <div class="space-y-2">
                                <Label>Writing</Label>
                                <Input
                                    type="number"
                                    step="0.5"
                                    bind:value={scores.writing}
                                    placeholder="Examples: 6.0"
                                />
                            </div>
                        </div>

                        <div class="space-y-2">
                            <Label>Thi tại (IDP/BC/Khác)</Label>
                            <div class="relative">
                                <MapPin
                                    class="absolute left-3 top-3 h-4 w-4 text-muted-foreground"
                                />
                                <Input
                                    class="pl-9"
                                    bind:value={examCenter}
                                    placeholder="Nhập tên trung tâm tổ chức thi..."
                                />
                            </div>
                        </div>
                    </div>
                {:else if step === 3}
                    <div class="space-y-6" in:fly={{ x: 20 }}>
                        <div class="text-center mb-6">
                            <h2 class="text-2xl font-bold">
                                Mục tiêu & Kế hoạch
                            </h2>
                        </div>

                        <div class="space-y-4">
                            <div class="space-y-2">
                                <Label class="text-base font-medium"
                                    >Mục tiêu Band Score của bạn?</Label
                                >
                                <div class="relative">
                                    <Trophy
                                        class="absolute left-3 top-3 h-4 w-4 text-amber-500"
                                    />
                                    <Input
                                        type="number"
                                        step="0.5"
                                        class="pl-9"
                                        bind:value={targetScore}
                                        placeholder="Examples: 7.0"
                                    />
                                </div>
                            </div>

                            <div class="space-y-2">
                                <Label class="text-base font-medium"
                                    >Thời gian học mỗi ngày (giờ)?</Label
                                >
                                <div class="relative">
                                    <Clock
                                        class="absolute left-3 top-3 h-4 w-4 text-blue-500"
                                    />
                                    <Input
                                        type="number"
                                        step="0.5"
                                        class="pl-9"
                                        bind:value={studyTime}
                                        placeholder="Examples: 2"
                                    />
                                </div>
                            </div>

                            <div class="space-y-2">
                                <Label class="text-base font-medium"
                                    >Mục đích học IELTS?</Label
                                >
                                <Input
                                    bind:value={goal}
                                    placeholder="Du học, Định cư, Xin việc..."
                                />
                            </div>
                        </div>
                    </div>
                {/if}
            </Card.Content>

            <Card.Footer class="flex justify-between bg-muted/30 p-6 border-t">
                {#if step > 1}
                    <Button variant="outline" onclick={prevStep}
                        >Quay lại</Button
                    >
                {:else}
                    <div></div>
                {/if}

                {#if step < 3}
                    <Button onclick={nextStep}
                        >Tiếp tục <ArrowRight class="ml-2 h-4 w-4" /></Button
                    >
                {:else}
                    <Button onclick={handleSubmit} disabled={loading}>
                        {#if loading}
                            Đang xử lý...
                        {:else}
                            Hoàn tất <Check class="ml-2 h-4 w-4" />
                        {/if}
                    </Button>
                {/if}
            </Card.Footer>
        </Card.Root>
    </div>
</main>
