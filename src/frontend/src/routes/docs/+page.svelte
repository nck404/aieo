<script>
    import { Button } from "$lib/components/ui/button";
    import {
        BookOpen,
        Headset,
        CheckCircle2,
        Lightbulb,
        Target,
        Info,
    } from "lucide-svelte";
    import { fade, fly } from "svelte/transition";
    import { onMount } from "svelte";

    let activeSection = $state("reading-intro");

    const sections = [
        {
            id: "reading-intro",
            label: "IELTS Reading: Giới thiệu",
            icon: BookOpen,
        },
        { id: "reading-types", label: "Các dạng bài Reading", icon: Target },
        {
            id: "reading-strategies",
            label: "Chiến thuật làm bài",
            icon: Lightbulb,
        },
        {
            id: "listening-intro",
            label: "IELTS Listening: Giới thiệu",
            icon: Headset,
        },
        {
            id: "listening-types",
            label: "Các dạng bài Listening",
            icon: Target,
        },
        {
            id: "listening-strategies",
            label: "Mẹo đạt điểm cao",
            icon: CheckCircle2,
        },
    ];

    function scrollTo(id) {
        activeSection = id;
        const el = document.getElementById(id);
        if (el) {
            window.scrollTo({
                top: el.offsetTop - 100,
                behavior: "smooth",
            });
        }
    }
</script>

<main class="min-h-screen pt-24 pb-20 bg-background/50">
    <div class="container mx-auto px-4 flex flex-col lg:flex-row gap-12">
        <!-- Sidebar Navigation -->
        <aside class="lg:w-72 flex-shrink-0">
            <div class="sticky top-24 space-y-2">
                <h2
                    class="text-xs font-bold uppercase tracking-widest text-muted-foreground px-4 mb-4"
                >
                    Mục lục hướng dẫn
                </h2>
                {#each sections as section}
                    <button
                        onclick={() => scrollTo(section.id)}
                        class="w-full flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-left font-medium {activeSection ===
                        section.id
                            ? 'bg-primary text-primary-foreground shadow-lg shadow-primary/20 scale-105'
                            : 'hover:bg-muted text-muted-foreground'}"
                    >
                        <section.icon class="h-4 w-4" />
                        <span class="text-sm">{section.label}</span>
                    </button>
                {/each}
            </div>
        </aside>

        <!-- Main Content Area -->
        <div class="flex-1 max-w-4xl space-y-20 pb-40">
            <!-- Reading Intro -->
            <section id="reading-intro" class="scroll-mt-32">
                <div
                    class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-primary/10 text-primary text-xs font-bold uppercase tracking-wider mb-6"
                >
                    <BookOpen class="h-3 w-3" /> Reading Division
                </div>
                <h1
                    class="text-5xl font-black tracking-tighter mb-8 leading-tight"
                >
                    Hướng dẫn học <br /><span class="text-primary italic"
                        >IELTS Reading</span
                    >
                </h1>
                <div
                    class="prose prose-lg dark:prose-invert max-w-none prose-headings:font-black prose-p:text-muted-foreground"
                >
                    <p>
                        Bài thi IELTS Reading kiểm tra khả năng đọc hiểu văn bản
                        học thuật và thực tiễn của bạn. Trong vòng 60 phút, bạn
                        sẽ phải xử lý 3 đoạn văn (Passages) với tổng số khoảng
                        2,700 từ.
                    </p>
                    <div
                        class="grid grid-cols-1 md:grid-cols-2 gap-4 not-prose my-8"
                    >
                        <div class="p-6 rounded-2xl bg-card border shadow-sm">
                            <h3 class="font-bold mb-2">Học thuật (Academic)</h3>
                            <p class="text-sm text-muted-foreground">
                                Các văn bản trích từ sách, tạp chí chuyên ngành,
                                phù hợp với người muốn đi du học.
                            </p>
                        </div>
                        <div class="p-6 rounded-2xl bg-card border shadow-sm">
                            <h3 class="font-bold mb-2">
                                Tổng quát (General Training)
                            </h3>
                            <p class="text-sm text-muted-foreground">
                                Văn bản mang tính thực tế đời sống, quảng cáo,
                                hướng dẫn công việc.
                            </p>
                        </div>
                    </div>
                </div>
            </section>

            <!-- Reading Types -->
            <section id="reading-types" class="scroll-mt-32">
                <h2 class="text-3xl font-black mb-8 flex items-center gap-3">
                    <Target class="h-8 w-8 text-primary" /> Các dạng bài phổ biến
                </h2>
                <div class="space-y-6">
                    <div
                        class="group p-8 rounded-3xl bg-card border hover:border-primary/50 transition-all shadow-sm"
                    >
                        <h3 class="text-xl font-bold mb-4">
                            1. Multiple Choice (Trắc nghiệm)
                        </h3>
                        <p class="text-muted-foreground mb-4">
                            Yêu cầu chọn đáp án đúng nhất trong 4 phương án (A,
                            B, C, D). Dạng này thường kiểm tra khả năng nắm bắt
                            thông tin chi tiết.
                        </p>
                        <ul class="space-y-2 text-sm">
                            <li class="flex items-center gap-2">
                                <CheckCircle2
                                    class="h-4 w-4 text-emerald-500"
                                /> Luôn đọc câu hỏi trước khi đọc đoạn văn.
                            </li>
                            <li class="flex items-center gap-2">
                                <CheckCircle2
                                    class="h-4 w-4 text-emerald-500"
                                /> Loại bỏ các đáp án hoàn toàn sai trước.
                            </li>
                        </ul>
                    </div>

                    <div
                        class="group p-8 rounded-3xl bg-card border hover:border-primary/50 transition-all shadow-sm"
                    >
                        <h3 class="text-xl font-bold mb-4">
                            2. Matching Headings (Nối tiêu đề)
                        </h3>
                        <p class="text-muted-foreground mb-4">
                            Yêu cầu chọn tiêu đề phù hợp nhất cho mỗi đoạn văn.
                            Dạng này kiểm tra khả năng tóm tắt ý chính toàn
                            đoạn.
                        </p>
                        <div
                            class="p-4 rounded-xl bg-amber-500/5 border border-amber-500/20 text-amber-600 dark:text-amber-400 text-sm flex gap-3"
                        >
                            <Info class="h-5 w-5 flex-shrink-0" />
                            <strong>Lưu ý:</strong> Tiêu đề thường mang tính tổng
                            quát, đừng bị lừa bởi các từ khóa xuất hiện lẻ tẻ.
                        </div>
                    </div>

                    <div
                        class="group p-8 rounded-3xl bg-card border hover:border-primary/50 transition-all shadow-sm"
                    >
                        <h3 class="text-xl font-bold mb-4">
                            3. True / False / Not Given
                        </h3>
                        <p class="text-muted-foreground mb-4">
                            Dạng bài "khó nhằn" nhất. Cần phân biệt kỹ giữa <strong
                                >False</strong
                            >
                            (thông tin trái ngược) và <strong>Not Given</strong>
                            (không được nhắc đến).
                        </p>
                    </div>
                </div>
            </section>

            <!-- Reading Strategies -->
            <section
                id="reading-strategies"
                class="scroll-mt-32 bg-primary/5 p-12 rounded-[40px] border border-primary/10"
            >
                <h2 class="text-3xl font-black mb-8">
                    Chiến thuật "Vàng" cho Reading
                </h2>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <div class="space-y-4">
                        <h4
                            class="font-bold text-primary flex items-center gap-2"
                        >
                            <div class="w-2 h-2 rounded-full bg-primary"></div>
                             Skimming
                        </h4>
                        <p
                            class="text-sm text-muted-foreground leading-relaxed"
                        >
                            Đọc lướt nhanh để hiểu nội dung tổng quát, cấu trúc
                            bài viết và ý chính của từng đoạn.
                        </p>
                    </div>
                    <div class="space-y-4">
                        <h4
                            class="font-bold text-primary flex items-center gap-2"
                        >
                            <div class="w-2 h-2 rounded-full bg-primary"></div>
                             Scanning
                        </h4>
                        <p
                            class="text-sm text-muted-foreground leading-relaxed"
                        >
                            Tìm kiếm từ khóa cụ thể (tên riêng, số liệu, thuật
                            ngữ) mà không cần đọc hết cả câu.
                        </p>
                    </div>
                    <div class="space-y-4">
                        <h4
                            class="font-bold text-primary flex items-center gap-2"
                        >
                            <div class="w-2 h-2 rounded-full bg-primary"></div>
                             Keyword Table
                        </h4>
                        <p
                            class="text-sm text-muted-foreground leading-relaxed"
                        >
                            Lập bảng từ đồng nghĩa (synonyms) để dự đoán cách
                            dùng từ trong đáp án khác với trong bài đọc.
                        </p>
                    </div>
                </div>
            </section>

            <div class="h-px bg-border"></div>

            <!-- Listening Intro -->
            <section id="listening-intro" class="scroll-mt-32">
                <div
                    class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-purple-500/10 text-purple-500 text-xs font-bold uppercase tracking-wider mb-6"
                >
                    <Headset class="h-3 w-3" /> Listening Division
                </div>
                <h1
                    class="text-5xl font-black tracking-tighter mb-8 leading-tight"
                >
                    Hướng dẫn học <br /><span class="text-purple-500 italic"
                        >IELTS Listening</span
                    >
                </h1>
                <div
                    class="prose prose-lg dark:prose-invert max-w-none prose-headings:font-black prose-p:text-muted-foreground"
                >
                    <p>
                        Bài thi IELTS Listening kéo dài 30 phút (cộng 10 phút
                        chuyển đáp án nếu thi giấy). Bạn sẽ nghe 4 Section với
                        độ khó tăng dần.
                    </p>
                    <ul>
                        <li>
                            <strong>Section 1:</strong> Đàm thoại đời thường (đặt
                            phòng khách sạn, hỏi đường).
                        </li>
                        <li>
                            <strong>Section 2:</strong> Độc thoại về chủ đề xã hội.
                        </li>
                        <li>
                            <strong>Section 3:</strong> Thảo luận nhóm về giáo dục/đào
                            tạo.
                        </li>
                        <li>
                            <strong>Section 4:</strong> Bài giảng học thuật của một
                            chuyên gia.
                        </li>
                    </ul>
                </div>
            </section>

            <!-- Listening Types -->
            <section id="listening-types" class="scroll-mt-32">
                <h2 class="text-3xl font-black mb-8 flex items-center gap-3">
                    <Target class="h-8 w-8 text-purple-500" /> Các dạng bài Listening
                </h2>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div
                        class="p-8 rounded-3xl bg-card border shadow-sm flex flex-col gap-4"
                    >
                        <div
                            class="w-10 h-10 rounded-2xl bg-purple-500/10 text-purple-600 flex items-center justify-center font-bold"
                        >
                            01
                        </div>
                        <h3 class="font-bold text-xl">Form Completion</h3>
                        <p class="text-sm text-muted-foreground">
                            Điền thông tin vào biểu mẫu (tên, số điện thoại,
                            ngày tháng). Luôn kiểm tra giới hạn từ (e.g. ONE
                            WORD ONLY).
                        </p>
                    </div>
                    <div
                        class="p-8 rounded-3xl bg-card border shadow-sm flex flex-col gap-4"
                    >
                        <div
                            class="w-10 h-10 rounded-2xl bg-purple-500/10 text-purple-600 flex items-center justify-center font-bold"
                        >
                            02
                        </div>
                        <h3 class="font-bold text-xl">Map/Diagram Labeling</h3>
                        <p class="text-sm text-muted-foreground">
                            Định vị các vị trí trên bản đồ theo hướng dẫn của
                            người nói (Left, Right, Opposite, Behind).
                        </p>
                    </div>
                </div>
            </section>

            <!-- Listening Strategies -->
            <section id="listening-strategies" class="scroll-mt-32">
                <h2 class="text-3xl font-black mb-8">
                    Mẹo đạt điểm cao Listening
                </h2>
                <div class="space-y-6">
                    <div
                        class="flex items-start gap-4 p-6 rounded-2xl bg-emerald-500/5 border border-emerald-500/10"
                    >
                        <div
                            class="w-8 h-8 rounded-full bg-emerald-500 text-white flex items-center justify-center flex-shrink-0 font-black"
                        >
                            1
                        </div>
                        <div class="space-y-1">
                            <h4 class="font-bold">Dự đoán (Prediction)</h4>
                            <p class="text-sm text-muted-foreground">
                                Tận dụng thời gian nghỉ để đọc câu hỏi và dự
                                đoán loại từ cần điền (danh từ, động từ, số
                                liệu).
                            </p>
                        </div>
                    </div>
                    <div
                        class="flex items-start gap-4 p-6 rounded-2xl bg-emerald-500/5 border border-emerald-500/10"
                    >
                        <div
                            class="w-8 h-8 rounded-full bg-emerald-500 text-white flex items-center justify-center flex-shrink-0 font-black"
                        >
                            2
                        </div>
                        <div class="space-y-1">
                            <h4 class="font-bold">Cẩn thận với các từ "Bẫy"</h4>
                            <p class="text-sm text-muted-foreground">
                                Người nói thường đưa ra một thông tin nhưng sau
                                đó lại sửa lại (e.g. "We meet at 10... oh wait,
                                let's make it 10:30").
                            </p>
                        </div>
                    </div>
                    <div
                        class="flex items-start gap-4 p-6 rounded-2xl bg-emerald-500/5 border border-emerald-500/10"
                    >
                        <div
                            class="w-8 h-8 rounded-full bg-emerald-500 text-white flex items-center justify-center flex-shrink-0 font-black"
                        >
                            3
                        </div>
                        <div class="space-y-1">
                            <h4 class="font-bold">Chính tả (Spelling)</h4>
                            <p class="text-sm text-muted-foreground">
                                Dù nghe đúng nhưng sai chính tả bạn vẫn mất
                                điểm. Hãy đặc biệt lưu ý số ít/số nhiều.
                            </p>
                        </div>
                    </div>
                </div>
            </section>
        </div>
    </div>
</main>

<style>
    :global(html) {
        scroll-behavior: smooth;
    }
</style>
