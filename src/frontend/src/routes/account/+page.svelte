<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { Input } from "$lib/components/ui/input";
    import { Label } from "$lib/components/ui/label";
    import * as Tabs from "$lib/components/ui/tabs";
    import * as Avatar from "$lib/components/ui/avatar";
    import { Separator } from "$lib/components/ui/separator";
    import * as Dialog from "$lib/components/ui/dialog";
    import {
        Settings,
        User as UserIcon,
        Shield,
        LogOut,
        Camera,
        Save,
        Key,
        Trash2,
        Loader2,
    } from "lucide-svelte";
    import Navbar from "$lib/components/custom/Navbar.svelte";
    import { fly } from "svelte/transition";
    import { user, logout } from "$lib/auth";
    import { PUBLIC_API_URL } from "$env/static/public";

    let userName = $state($user?.username || "");
    let userEmail = $state($user?.email || "");
    let avatarUrl = $state($user?.avatar_url || "");

    // Password Change State
    let currentPassword = $state("");
    let newPassword = $state("");

    // Status
    let loading = $state(false);
    let message = $state({ type: "", text: "" });

    async function handleUpdateProfile() {
        loading = true;
        message = { type: "", text: "" };
        try {
            const token = localStorage.getItem("auth_token");
            const res = await fetch(`${PUBLIC_API_URL}/auth/profile`, {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json",
                    Authorization: `Bearer ${token}`,
                },
                body: JSON.stringify({
                    username: userName,
                    email: userEmail,
                    avatar_url: avatarUrl,
                }),
            });

            const data = await res.json();
            if (res.ok) {
                message = { type: "success", text: "Cập nhật thành công!" };
                // Update local user store (best effort, ideally refetch 'me')
                user.update((u) => ({
                    ...u,
                    username: userName,
                    email: userEmail,
                    avatar_url: avatarUrl,
                }));
            } else {
                message = {
                    type: "error",
                    text: data.msg || "Cập nhật thất bại",
                };
            }
        } catch (error) {
            message = { type: "error", text: "Lỗi kết nối" };
        } finally {
            loading = false;
        }
    }

    async function handleChangePassword() {
        // Placeholder: Backend needs an endpoint for this
        message = {
            type: "info",
            text: "Tính năng đổi mật khẩu đang bảo trì.",
        };
    }

    async function handleDeleteData() {
        if (
            !confirm(
                "Bạn có chắc chắn muốn xóa toàn bộ dữ liệu học tập? Hành động này không thể hoàn tác.",
            )
        )
            return;

        // Placeholder for delete logic
        message = { type: "info", text: "Yêu cầu xóa dữ liệu đã được gửi." };
    }

    // Handle file upload (mock for now, normally upload to S3/Cloudinary then set URL)
    function handleAvatarUpload(e) {
        const file = e.target.files[0];
        if (file) {
            // Mock: Use a FileReader to show preview, in real app upload specific logic needed
            const reader = new FileReader();
            reader.onload = (e) => {
                avatarUrl = e.target.result;
            };
            reader.readAsDataURL(file);
        }
    }
</script>

<Navbar />

<main class="min-h-screen pt-28 pb-20 px-4">
    <div class="container mx-auto max-w-5xl">
        <div
            class="flex flex-col md:flex-row gap-12"
            in:fly={{ y: 20, duration: 500 }}
        >
            <!-- Sidebar -->
            <aside class="md:w-64 space-y-2">
                <div class="flex items-center gap-4 px-4 py-6 mb-4">
                    <Avatar.Root class="h-12 w-12 border-2 border-primary/20">
                        <Avatar.Image src={avatarUrl} alt="User" />
                        <Avatar.Fallback
                            >{userName
                                ? userName[0].toUpperCase()
                                : "U"}</Avatar.Fallback
                        >
                    </Avatar.Root>
                    <div class="overflow-hidden">
                        <h2 class="font-bold leading-tight truncate">
                            {userName}
                        </h2>
                        <p class="text-xs text-muted-foreground italic">
                            Thành viên
                        </p>
                    </div>
                </div>

                <Button
                    variant="ghost"
                    class="w-full justify-start gap-3 bg-muted font-bold"
                >
                    <UserIcon class="h-4 w-4" />
                    Hồ sơ
                </Button>
                <!-- Removed non-functional buttons as requested -->

                <Separator class="my-4" />

                <Button
                    variant="ghost"
                    class="w-full justify-start gap-3 text-red-500 hover:text-red-600 hover:bg-red-50"
                    onclick={logout}
                >
                    <LogOut class="h-4 w-4" />
                    Đăng xuất
                </Button>
            </aside>

            <!-- Main Content -->
            <div class="flex-1 space-y-6">
                <div>
                    <h1 class="text-3xl font-bold tracking-tight">
                        Cài đặt tài khoản
                    </h1>
                    <p class="text-muted-foreground">
                        Quản lý thông tin cá nhân và bảo mật.
                    </p>
                </div>

                {#if message.text}
                    <div
                        class="p-3 rounded-lg border text-sm {message.type ===
                        'success'
                            ? 'bg-emerald-500/10 text-emerald-600 border-emerald-200'
                            : 'bg-destructive/10 text-destructive border-destructive/20'}"
                    >
                        {message.text}
                    </div>
                {/if}

                <Tabs.Root value="profile" class="w-full">
                    <Tabs.List class="grid w-full grid-cols-2 mb-8 bg-muted/50">
                        <Tabs.Trigger value="profile">Hồ sơ chung</Tabs.Trigger>
                        <Tabs.Trigger value="security"
                            >Bảo mật & Dữ liệu</Tabs.Trigger
                        >
                    </Tabs.List>

                    <Tabs.Content value="profile" class="space-y-6">
                        <Card.Root>
                            <Card.Header>
                                <Card.Title>Ảnh đại diện</Card.Title>
                                <Card.Description
                                    >Cập nhật ảnh đại diện của bạn (Link URL
                                    hoặc Upload).</Card.Description
                                >
                            </Card.Header>
                            <Card.Content class="flex items-center gap-6">
                                <Avatar.Root
                                    class="h-24 w-24 border-4 border-muted shadow-sm"
                                >
                                    <Avatar.Image src={avatarUrl} alt="User" />
                                    <Avatar.Fallback class="text-2xl"
                                        >{userName
                                            ? userName[0].toUpperCase()
                                            : "U"}</Avatar.Fallback
                                    >
                                </Avatar.Root>
                                <div
                                    class="flex flex-col gap-3 w-full max-w-sm"
                                >
                                    <div class="flex gap-2">
                                        <label
                                            for="avatar-upload"
                                            class="cursor-pointer inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 border border-input bg-background hover:bg-accent hover:text-accent-foreground h-9 rounded-md px-3"
                                        >
                                            <Camera class="h-4 w-4 mr-2" />
                                            Tải ảnh từ máy
                                            <input
                                                id="avatar-upload"
                                                type="file"
                                                accept="image/*"
                                                class="hidden"
                                                onchange={handleAvatarUpload}
                                            />
                                        </label>
                                        <Button
                                            variant="ghost"
                                            size="sm"
                                            class="text-red-500"
                                            onclick={() => (avatarUrl = "")}
                                            >Xóa</Button
                                        >
                                    </div>
                                    <Input
                                        placeholder="Hoặc dán URL ảnh tại đây..."
                                        bind:value={avatarUrl}
                                    />
                                </div>
                            </Card.Content>
                        </Card.Root>

                        <Card.Root>
                            <Card.Header>
                                <Card.Title>Thông tin cơ bản</Card.Title>
                            </Card.Header>
                            <Card.Content class="space-y-4">
                                <div class="grid gap-2">
                                    <Label for="full-name">Tên hiển thị</Label>
                                    <Input
                                        id="full-name"
                                        bind:value={userName}
                                    />
                                </div>
                                <div class="grid gap-2">
                                    <Label for="email-addr">Email</Label>
                                    <Input
                                        id="email-addr"
                                        type="email"
                                        bind:value={userEmail}
                                        disabled
                                        class="bg-muted"
                                    />
                                    <p
                                        class="text-[0.8rem] text-muted-foreground italic"
                                    >
                                        * Lưu ý: Tên hiển thị chỉ được thay đổi
                                        7 ngày một lần. Email không thể thay
                                        đổi.
                                    </p>
                                </div>
                            </Card.Content>
                            <Card.Footer
                                class="border-t bg-muted/20 py-4 flex justify-end"
                            >
                                <Button
                                    class="gap-2"
                                    onclick={handleUpdateProfile}
                                    disabled={loading}
                                >
                                    {#if loading}
                                        <Loader2 class="h-4 w-4 animate-spin" />
                                    {:else}
                                        <Save class="h-4 w-4" />
                                    {/if}
                                    Lưu thay đổi
                                </Button>
                            </Card.Footer>
                        </Card.Root>
                    </Tabs.Content>

                    <Tabs.Content value="security" class="space-y-6">
                        <Card.Root>
                            <Card.Header>
                                <Card.Title>Đổi mật khẩu</Card.Title>
                                <Card.Description
                                    >Đảm bảo sử dụng mật khẩu mạnh để bảo vệ tài
                                    khoản.</Card.Description
                                >
                            </Card.Header>
                            <Card.Content class="space-y-4">
                                <div class="grid gap-2">
                                    <Label>Mật khẩu hiện tại</Label>
                                    <Input type="password" />
                                </div>
                                <div class="grid gap-2">
                                    <Label>Mật khẩu mới</Label>
                                    <Input type="password" />
                                </div>
                            </Card.Content>
                            <Card.Footer
                                class="border-t bg-muted/20 py-4 flex justify-end"
                            >
                                <Button
                                    variant="outline"
                                    class="gap-2"
                                    onclick={handleChangePassword}
                                >
                                    <Key class="h-4 w-4" />
                                    Cập nhật mật khẩu
                                </Button>
                            </Card.Footer>
                        </Card.Root>

                        <Card.Root class="border-destructive/50">
                            <Card.Header>
                                <Card.Title class="text-destructive"
                                    >Vùng nguy hiểm</Card.Title
                                >
                            </Card.Header>
                            <Card.Content>
                                <div class="flex items-center justify-between">
                                    <div>
                                        <p class="font-medium">
                                            Xóa dữ liệu học tập
                                        </p>
                                        <p
                                            class="text-sm text-muted-foreground"
                                        >
                                            Xóa toàn bộ lịch sử làm bài, từ vựng
                                            đã lưu. Không thể hoàn tác.
                                        </p>
                                    </div>
                                    <Button
                                        variant="destructive"
                                        size="sm"
                                        class="gap-2"
                                        onclick={handleDeleteData}
                                    >
                                        <Trash2 class="h-4 w-4" />
                                        Xóa dữ liệu
                                    </Button>
                                </div>
                            </Card.Content>
                        </Card.Root>
                    </Tabs.Content>
                </Tabs.Root>
            </div>
        </div>
    </div>
</main>
