<script>
    import { Button } from "$lib/components/ui/button";
    import * as Card from "$lib/components/ui/card";
    import * as Accordion from "$lib/components/ui/accordion";
    import {
        ArrowRight,
        BookOpen,
        Headphones,
        Brain,
        CheckCircle2,
        Star,
        Zap,
        Target,
    } from "lucide-svelte";
    import { reveal } from "$lib/actions";

    const features = [
        {
            id: "reading",
            title: "Kỹ năng Reading",
            desc: "Kho bài đọc khổng lồ chuẩn format IELTS, tích hợp từ điển tra nhanh và giải thích đáp án chi tiết.",
            icon: BookOpen,
            color: "text-blue-500",
            bg: "bg-blue-500/10",
        },
        {
            id: "listening",
            title: "Kỹ năng Listening",
            desc: "Luyện nghe với audio chất lượng cao, chia theo từng Section với transcript đầy đủ và chính xác.",
            icon: Headphones,
            color: "text-purple-500",
            bg: "bg-purple-500/10",
        },
        {
            id: "vocabulary",
            title: "Từ vựng trọng tâm",
            desc: "Tổng hợp từ vựng theo chủ đề thường gặp trong kỳ thi, giúp bạn mở rộng vốn từ nhanh chóng.",
            icon: Brain,
            color: "text-emerald-500",
            bg: "bg-emerald-500/10",
        },
    ];

    const faqs = [
        {
            q: "AIEO có phù hợp cho người mới bắt đầu không?",
            a: "Chắc chắn rồi! Chúng tôi có các bài tập từ cơ bản đến nâng cao, giúp bạn xây dựng nền tảng vững chắc trước khi thực chiến với đề thi thật.",
        },
        {
            q: "Tôi có thể theo dõi tiến độ học tập không?",
            a: "Có, hệ thống sẽ lưu lại lịch sử làm bài và điểm số của bạn, giúp bạn dễ dàng theo dõi sự tiến bộ của mình qua từng ngày.",
        },
        {
            q: "Hệ thống có tương thích với điện thoại không?",
            a: "Ứng dụng web được tối ưu hoàn hảo cho mọi thiết bị, bạn có thể luyện tập thoải mái trên cả máy tính, tablet và smartphone.",
        },
    ];
</script>

<main class="relative bg-transparent">
    <!-- Hero -->
    <section
        class="relative container mx-auto px-4 pt-32 pb-20 md:pt-48 md:pb-32 text-center"
    >
        <div
            class="inline-flex items-center gap-2 px-3 py-1 rounded-full border bg-muted/50 text-sm font-medium mb-8 animate-in fade-in slide-in-from-bottom-4 duration-500"
        >
            <Target class="h-4 w-4 text-primary" />
            <span>Luyện thi IELTS Online hiệu quả</span>
        </div>

        <h1
            class="text-5xl md:text-7xl font-extrabold tracking-tight mb-8 animate-in fade-in slide-in-from-bottom-8 duration-700 delay-100"
        >
            Chinh phục mục tiêu <br />
            <span
                class="text-transparent bg-clip-text bg-gradient-to-r from-primary to-purple-500"
                >IELTS 8.0+</span
            >
        </h1>

        <p
            class="text-xl text-muted-foreground max-w-2xl mx-auto mb-10 animate-in fade-in slide-in-from-bottom-8 duration-700 delay-200"
        >
            Nền tảng học IELTS toàn diện với kho tài liệu chuẩn xác. Cung cấp
            đầy đủ công cụ để bạn rèn luyện 4 kỹ năng và tự tin bước vào phòng
            thi.
        </p>

        <div
            class="flex flex-col sm:flex-row items-center justify-center gap-4 animate-in fade-in slide-in-from-bottom-8 duration-700 delay-300"
        >
            <Button
                size="lg"
                class="h-14 px-8 text-lg font-bold group"
                href="/register"
            >
                Bắt đầu học ngay
                <ArrowRight
                    class="ml-2 h-5 w-5 group-hover:translate-x-1 transition-transform"
                />
            </Button>
            <Button
                size="lg"
                variant="outline"
                class="h-14 px-8 text-lg font-medium"
                href="/reading"
            >
                Khám phá thư viện
            </Button>
        </div>

        <div
            class="mt-20 flex flex-wrap justify-center gap-8 md:gap-16 opacity-60 grayscale hover:grayscale-0 transition-all duration-500"
        >
            <div class="flex items-center gap-2 font-bold text-xl">
                <Star class="h-6 w-6 fill-primary text-primary" /> Chuẩn format BC
            </div>
            <div class="flex items-center gap-2 font-bold text-xl">
                <Zap class="h-6 w-6 text-primary" /> Tương thích IDP
            </div>
            <div class="flex items-center gap-2 font-bold text-xl">
                <CheckCircle2 class="h-6 w-6 text-primary" /> Sát đề thi thật
            </div>
        </div>
    </section>

    <!-- Features -->
    <section class="bg-muted/30 py-24 border-y overflow-hidden" use:reveal>
        <div class="container mx-auto px-4">
            <div class="text-center mb-16">
                <h2 class="text-3xl md:text-4xl font-bold mb-4">
                    Công cụ luyện tập chuyên sâu
                </h2>
                <p class="text-muted-foreground max-w-xl mx-auto">
                    Hệ thống bài tập phong phú, bám sát cấu trúc đề thi thực tế,
                    giúp bạn làm quen với áp lực phòng thi ngay tại nhà.
                </p>
            </div>

            <div class="grid md:grid-cols-3 gap-8">
                {#each features as feature, i}
                    <div use:reveal={{ delay: i * 150 }}>
                        <Card.Root
                            class="group border-none bg-background shadow-none hover:shadow-xl transition-all duration-300 hover:-translate-y-1"
                        >
                            <Card.Header>
                                <div
                                    class="w-12 h-12 rounded-xl {feature.bg} {feature.color} flex items-center justify-center mb-4 transition-transform group-hover:scale-110"
                                >
                                    <feature.icon class="h-6 w-6" />
                                </div>
                                <Card.Title class="text-xl font-bold"
                                    >{feature.title}</Card.Title
                                >
                                <Card.Description
                                    class="pt-2 text-base leading-relaxed"
                                >
                                    {feature.desc}
                                </Card.Description>
                            </Card.Header>
                            <Card.Content>
                                <ul class="space-y-3">
                                    <li
                                        class="flex items-center gap-2 text-sm text-muted-foreground"
                                    >
                                        <CheckCircle2
                                            class="h-4 w-4 text-emerald-500"
                                        /> Kho đề thi phong phú
                                    </li>
                                    <li
                                        class="flex items-center gap-2 text-sm text-muted-foreground"
                                    >
                                        <CheckCircle2
                                            class="h-4 w-4 text-emerald-500"
                                        /> Giải thích chi tiết
                                    </li>
                                </ul>
                            </Card.Content>
                        </Card.Root>
                    </div>
                {/each}
            </div>
        </div>
    </section>

    <!-- FAQ -->
    <section class="py-24" use:reveal>
        <div class="container mx-auto px-4 max-w-3xl">
            <h2 class="text-3xl font-bold mb-12 text-center">
                Câu hỏi thường gặp
            </h2>
            <Accordion.Root type="single" class="w-full">
                {#each faqs as faq, i}
                    <Accordion.Item value="item-{i}">
                        <Accordion.Trigger
                            class="text-left font-semibold text-lg"
                            >{faq.q}</Accordion.Trigger
                        >
                        <Accordion.Content
                            class="text-muted-foreground text-base"
                        >
                            {faq.a}
                        </Accordion.Content>
                    </Accordion.Item>
                {/each}
            </Accordion.Root>
        </div>
    </section>

    <!-- CTA -->
    <section class="container mx-auto px-4 py-24" use:reveal>
        <div
            class="bg-primary rounded-3xl p-12 md:p-24 text-center text-primary-foreground relative overflow-hidden"
        >
            <div
                class="absolute inset-0 bg-gradient-to-br from-primary via-primary to-purple-600"
            ></div>
            <div class="relative z-10">
                <h2 class="text-4xl md:text-5xl font-extrabold mb-6">
                    Làm chủ IELTS ngay hôm nay
                </h2>
                <p
                    class="text-primary-foreground/80 text-xl max-w-2xl mx-auto mb-10"
                >
                    Đồng hành cùng hàng ngàn học viên chinh phục chứng chỉ quốc
                    tế. Mọi tài liệu đều miễn phí và sẵn sàng cho bạn.
                </p>
                <div class="flex justify-center gap-4">
                    <Button
                        size="lg"
                        variant="secondary"
                        class="h-14 px-10 text-lg font-bold shadow-2xl hover:scale-105 transition-transform"
                        href="/register"
                    >
                        Tạo tài khoản học ngay
                    </Button>
                </div>
            </div>
        </div>
    </section>
</main>

<footer class="border-t py-12 bg-muted/20">
    <div class="container mx-auto px-4 text-center">
        <div
            class="flex items-center justify-center gap-2 font-bold text-xl mb-4"
        >
            <div
                class="w-6 h-6 bg-primary rounded flex items-center justify-center text-primary-foreground text-xs"
            >
                A
            </div>
            AIEO
        </div>
        <p class="text-muted-foreground text-sm">
            &copy; 2026 AIEO Learning Platform. Bảo lưu mọi quyền.
        </p>
    </div>
</footer>
