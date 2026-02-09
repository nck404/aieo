<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { Input } from "$lib/components/ui/input";
    import { Label } from "$lib/components/ui/label";
    import { UserPlus, ArrowRight, Check, Loader2 } from "lucide-svelte";
    import { fly, fade } from "svelte/transition";
    import { register } from "$lib/auth";
    import { goto } from "$app/navigation";

    let username = $state("");
    let email = $state("");
    let password = $state("");
    let loading = $state(false);
    let errorMessage = $state("");
    let successMessage = $state("");

    async function handleRegister() {
        if (!username || !email || !password) {
            errorMessage = "Vui lòng điền đầy đủ thông tin";
            return;
        }

        const token = window.grecaptcha.getResponse();
        if (!token) {
            errorMessage = "Vui lòng xác thực bạn không phải là robot";
            return;
        }

        loading = true;
        errorMessage = "";

        const res = await register(username, email, password, token);

        if (res.success) {
            successMessage = "Đăng ký thành công! Đang chuyển hướng...";
            setTimeout(() => goto("/login"), 2000);
        } else {
            errorMessage = res.error || "Đăng ký thất bại";
            loading = false;
        }
    }

    const benefits = [
        "Lộ trình học AI cá nhân hóa",
        "Thư viện 500+ bài Reading/Listening",
        "Chấm chữa Writing/Speaking bằng AI",
        "Theo dõi tiến độ Band Score real-time",
    ];
</script>

<svelte:head>
    <script src="https://www.google.com/recaptcha/api.js" async defer></script>
</svelte:head>

<main class="min-h-screen flex items-center justify-center pt-24 pb-12 px-4">
    <div class="absolute inset-0 bg-muted/20 -z-10"></div>

    <div
        in:fly={{ y: 20, duration: 500 }}
        class="flex flex-col md:flex-row gap-12 max-w-5xl w-full items-center"
    >
        <!-- Benefits Section -->
        <div class="flex-1 space-y-8 hidden md:block">
            <h1 class="text-5xl font-extrabold tracking-tight">
                Bắt đầu hành trình <span class="text-primary italic"
                    >IELTS 8.0</span
                > ngay hôm nay.
            </h1>
            <ul class="space-y-4">
                {#each benefits as benefit}
                    <li class="flex items-center gap-3 text-lg font-medium">
                        <div
                            class="w-6 h-6 rounded-full bg-primary/10 text-primary flex items-center justify-center shrink-0"
                        >
                            <Check class="h-4 w-4" />
                        </div>
                        {benefit}
                    </li>
                {/each}
            </ul>
        </div>

        <!-- Register Card -->
        <div class="w-full max-w-md">
            <Card.Root class="border-none shadow-2xl overflow-hidden">
                <div class="h-3 bg-primary"></div>
                <Card.Header class="space-y-1 pb-8 text-center">
                    <div
                        class="w-12 h-12 bg-primary/10 text-primary rounded-xl flex items-center justify-center mx-auto mb-4"
                    >
                        <UserPlus class="h-6 w-6" />
                    </div>
                    <Card.Title class="text-3xl font-bold tracking-tight"
                        >Tạo tài khoản mới</Card.Title
                    >
                    <Card.Description>
                        Trở thành hội viên ưu tú của cộng đồng AIEO
                    </Card.Description>
                </Card.Header>
                <Card.Content class="grid gap-5">
                    {#if errorMessage}
                        <div
                            class="bg-destructive/10 text-destructive text-sm p-3 rounded-lg border border-destructive/20 animate-in fade-in zoom-in-95"
                            transition:fade
                        >
                            {errorMessage}
                        </div>
                    {/if}
                    {#if successMessage}
                        <div
                            class="bg-emerald-500/10 text-emerald-500 text-sm p-3 rounded-lg border border-emerald-500/20 animate-in fade-in zoom-in-95"
                            transition:fade
                        >
                            {successMessage}
                        </div>
                    {/if}

                    <div class="grid gap-2">
                        <Label for="username">Tên đăng nhập</Label>
                        <Input
                            id="username"
                            placeholder="username123"
                            bind:value={username}
                            class="h-11"
                        />
                    </div>
                    <div class="grid gap-2">
                        <Label for="email">Email</Label>
                        <Input
                            id="email"
                            type="email"
                            placeholder="name@example.com"
                            bind:value={email}
                            class="h-11"
                        />
                    </div>
                    <div class="grid gap-2">
                        <Label for="password">Mật khẩu</Label>
                        <Input
                            id="password"
                            type="password"
                            placeholder="Tối thiểu 8 ký tự"
                            bind:value={password}
                            class="h-11"
                        />
                    </div>

                    <div class="flex justify-center my-2">
                        <div
                            class="g-recaptcha"
                            data-sitekey="6LeIxAcTAAAAAJcZVRqyHh71UMIEGNQ_MXjiZKhI"
                        ></div>
                    </div>

                    <Button
                        class="w-full h-11 font-bold mt-2"
                        size="lg"
                        onclick={handleRegister}
                        disabled={loading}
                    >
                        {#if loading}
                            <Loader2 class="mr-2 h-4 w-4 animate-spin" />
                            Đang xử lý...
                        {:else}
                            Đăng ký miễn phí
                            <ArrowRight class="ml-2 h-4 w-4" />
                        {/if}
                    </Button>
                </Card.Content>
                <Card.Footer class="bg-muted/30 border-t py-6">
                    <p class="text-sm text-center w-full text-muted-foreground">
                        Đã có tài khoản?
                        <a
                            href="/login"
                            class="font-bold text-primary hover:underline ml-1"
                            >Đăng nhập</a
                        >
                    </p>
                </Card.Footer>
            </Card.Root>
        </div>
    </div>
</main>
