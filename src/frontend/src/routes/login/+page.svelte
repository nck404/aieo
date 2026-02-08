<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { Input } from "$lib/components/ui/input";
    import { Label } from "$lib/components/ui/label";
    import { Checkbox } from "$lib/components/ui/checkbox";
    import { LogIn, ArrowRight, Loader2 } from "lucide-svelte";
    import { fade, fly } from "svelte/transition";
    import { login } from "$lib/auth";
    import { goto } from "$app/navigation";

    let usernameOrEmail = $state("");
    let password = $state("");
    let loading = $state(false);
    let errorMessage = $state("");

    async function handleLogin() {
        if (!usernameOrEmail || !password) {
            errorMessage = "Vui lòng nhập tên đăng nhập và mật khẩu";
            return;
        }

        loading = true;
        errorMessage = "";

        const res = await login(usernameOrEmail, password);

        if (res.success) {
            goto("/ielts");
        } else {
            errorMessage = res.error || "Đăng nhập thất bại";
            loading = false;
        }
    }
</script>

<main class="min-h-screen flex items-center justify-center pt-20 px-4">
    <div class="absolute inset-0 bg-muted/20 -z-10"></div>

    <div in:fly={{ y: 20, duration: 500 }} class="w-full max-w-md">
        <Card.Root class="border-none shadow-2xl overflow-hidden">
            <div class="h-3 bg-primary"></div>
            <Card.Header class="space-y-1 pb-8">
                <div
                    class="w-12 h-12 bg-primary/10 text-primary rounded-xl flex items-center justify-center mb-4"
                >
                    <LogIn class="h-6 w-6" />
                </div>
                <Card.Title class="text-3xl font-bold tracking-tight"
                    >Chào mừng quay lại</Card.Title
                >
                <Card.Description>
                    Đăng nhập để tiếp tục hành trình chinh phục IELTS 8.0+
                </Card.Description>
            </Card.Header>
            <Card.Content class="grid gap-6">
                {#if errorMessage}
                    <div
                        class="bg-destructive/10 text-destructive text-sm p-3 rounded-lg border border-destructive/20 animate-in fade-in zoom-in-95"
                        transition:fade
                    >
                        {errorMessage}
                    </div>
                {/if}

                <div class="grid gap-2">
                    <Label for="username">Tên đăng nhập hoặc Email</Label>
                    <Input
                        id="username"
                        type="text"
                        placeholder="username"
                        bind:value={usernameOrEmail}
                        class="h-11"
                    />
                </div>
                <div class="grid gap-2">
                    <div class="flex items-center justify-between">
                        <Label for="password">Mật khẩu</Label>
                        <a
                            href="/forgot-password"
                            class="text-sm font-medium text-primary hover:underline"
                            >Quên mật khẩu?</a
                        >
                    </div>
                    <Input
                        id="password"
                        type="password"
                        placeholder="••••••••"
                        bind:value={password}
                        class="h-11"
                    />
                </div>
                <div class="flex items-center space-x-2">
                    <Checkbox id="remember" />
                    <Label
                        for="remember"
                        class="text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"
                        >Ghi nhớ đăng nhập</Label
                    >
                </div>
                <Button
                    class="w-full h-11 font-bold"
                    size="lg"
                    onclick={handleLogin}
                    disabled={loading}
                >
                    {#if loading}
                        <Loader2 class="mr-2 h-4 w-4 animate-spin" />
                        Đang xử lý...
                    {:else}
                        Đăng nhập
                        <ArrowRight class="ml-2 h-4 w-4" />
                    {/if}
                </Button>
            </Card.Content>
            <Card.Footer class="bg-muted/30 border-t py-6 flex flex-col gap-4">
                <p class="text-sm text-center text-muted-foreground">
                    Chưa có tài khoản?
                    <a
                        href="/register"
                        class="font-bold text-primary hover:underline ml-1"
                        >Đăng ký ngay</a
                    >
                </p>
            </Card.Footer>
        </Card.Root>

        <p class="text-xs text-center text-muted-foreground mt-8 px-8">
            Bằng việc tiếp tục, bạn đồng ý với Điều khoản Dịch vụ và Chính sách
            Quyền riêng tư của AIEO.
        </p>
    </div>
</main>
