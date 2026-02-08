<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import { Input } from "$lib/components/ui/input";
    import { Label } from "$lib/components/ui/label";
    import * as Tabs from "$lib/components/ui/tabs";
    import * as Avatar from "$lib/components/ui/avatar";
    import { Separator } from "$lib/components/ui/separator";
    import {
        Settings,
        User,
        Bell,
        Shield,
        LogOut,
        Camera,
        Save,
    } from "lucide-svelte";
    import Navbar from "$lib/components/custom/Navbar.svelte";
    import { fly } from "svelte/transition";

    let userName = $state("Nguyễn Văn A");
    let userEmail = $state("vna@example.com");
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
                        <Avatar.Image
                            src="https://github.com/shadcn.png"
                            alt="User"
                        />
                        <Avatar.Fallback>NA</Avatar.Fallback>
                    </Avatar.Root>
                    <div>
                        <h2 class="font-bold leading-tight">{userName}</h2>
                        <p class="text-xs text-muted-foreground italic">
                            Thành viên Premium
                        </p>
                    </div>
                </div>

                <Button
                    variant="ghost"
                    class="w-full justify-start gap-3 bg-muted font-bold"
                >
                    <User class="h-4 w-4" />
                    Hồ sơ
                </Button>
                <Button
                    variant="ghost"
                    class="w-full justify-start gap-3 text-muted-foreground hover:text-foreground"
                >
                    <Shield class="h-4 w-4" />
                    Bảo mật
                </Button>
                <Button
                    variant="ghost"
                    class="w-full justify-start gap-3 text-muted-foreground hover:text-foreground"
                >
                    <Bell class="h-4 w-4" />
                    Thông báo
                </Button>

                <Separator class="my-4" />

                <Button
                    variant="ghost"
                    class="w-full justify-start gap-3 text-red-500 hover:text-red-600 hover:bg-red-50"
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
                        Quản lý thông tin cá nhân và thiết lập bảo mật của bạn.
                    </p>
                </div>

                <Tabs.Root value="profile" class="w-full">
                    <Tabs.List class="grid w-full grid-cols-2 mb-8 bg-muted/50">
                        <Tabs.Trigger value="profile"
                            >Thông tin cá nhân</Tabs.Trigger
                        >
                        <Tabs.Trigger value="preferences"
                            >Tùy chọn học tập</Tabs.Trigger
                        >
                    </Tabs.List>

                    <Tabs.Content value="profile" class="space-y-6">
                        <Card.Root>
                            <Card.Header>
                                <Card.Title>Ảnh đại diện</Card.Title>
                                <Card.Description
                                    >Thay đổi ảnh hồ sơ để bạn bè dễ dàng nhận
                                    ra bạn.</Card.Description
                                >
                            </Card.Header>
                            <Card.Content class="flex items-center gap-6">
                                <Avatar.Root
                                    class="h-20 w-20 border-4 border-muted shadow-sm"
                                >
                                    <Avatar.Image
                                        src="https://github.com/shadcn.png"
                                        alt="User"
                                    />
                                    <Avatar.Fallback>NA</Avatar.Fallback>
                                </Avatar.Root>
                                <div class="flex gap-2">
                                    <Button
                                        variant="outline"
                                        size="sm"
                                        class="gap-2"
                                    >
                                        <Camera class="h-4 w-4" />
                                        Tải ảnh lên
                                    </Button>
                                    <Button
                                        variant="ghost"
                                        size="sm"
                                        class="text-red-500">Xóa</Button
                                    >
                                </div>
                            </Card.Content>
                        </Card.Root>

                        <Card.Root>
                            <Card.Header>
                                <Card.Title>Thông tin cơ bản</Card.Title>
                            </Card.Header>
                            <Card.Content class="space-y-4">
                                <div class="grid gap-2">
                                    <Label for="full-name">Họ và tên</Label>
                                    <Input
                                        id="full-name"
                                        bind:value={userName}
                                    />
                                </div>
                                <div class="grid gap-2">
                                    <Label for="email-addr">Email liên hệ</Label
                                    >
                                    <Input
                                        id="email-addr"
                                        type="email"
                                        bind:value={userEmail}
                                    />
                                </div>
                                <div class="grid gap-2">
                                    <Label for="bio">Giới thiệu ngắn</Label>
                                    <Input
                                        id="bio"
                                        placeholder="Về mục tiêu IELTS của bạn..."
                                    />
                                </div>
                            </Card.Content>
                            <Card.Footer
                                class="border-t bg-muted/20 py-4 flex justify-end"
                            >
                                <Button class="gap-2">
                                    <Save class="h-4 w-4" />
                                    Lưu thay đổi
                                </Button>
                            </Card.Footer>
                        </Card.Root>
                    </Tabs.Content>

                    <Tabs.Content value="preferences">
                        <Card.Root>
                            <Card.Header>
                                <Card.Title>Mục tiêu Band Score</Card.Title>
                                <Card.Description
                                    >Chúng tôi sẽ điều chỉnh độ khó của bài tập
                                    dựa trên mục tiêu này.</Card.Description
                                >
                            </Card.Header>
                            <Card.Content class="space-y-4">
                                <p class="text-sm italic text-muted-foreground">
                                    Phần này đang được phát triển...
                                </p>
                            </Card.Content>
                        </Card.Root>
                    </Tabs.Content>
                </Tabs.Root>
            </div>
        </div>
    </div>
</main>
