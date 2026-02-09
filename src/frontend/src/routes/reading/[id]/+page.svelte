<script>
    import { page } from "$app/state";
    import { Button } from "$lib/components/ui/button";
    import { Input } from "$lib/components/ui/input";
    import { Badge } from "$lib/components/ui/badge";
    import { Separator } from "$lib/components/ui/separator";
    import {
        Clock,
        BookOpen,
        Highlighter,
        Trash2 as TrashIcon,
        ArrowLeft,
        ChevronDown,
        Check,
        X,
    } from "lucide-svelte";
    import { onMount, onDestroy } from "svelte";

    let test = $state(null);
    let loading = $state(true);
    let timeLeft = $state(0);
    let answers = $state({});
    let submitted = $state(false);
    let passageElement = $state(null);
    let timer;

    const highlightColors = [
        {
            id: "yellow",
            name: "Vàng",
            class: "bg-yellow-200 dark:bg-yellow-900/50 text-yellow-900 dark:text-yellow-100",
            hex: "#fef08a",
        },
        {
            id: "green",
            name: "Xanh lá",
            class: "bg-green-200 dark:bg-green-900/50 text-green-900 dark:text-green-100",
            hex: "#bbf7d0",
        },
        {
            id: "blue",
            name: "Xanh dương",
            class: "bg-blue-200 dark:bg-blue-900/50 text-blue-900 dark:text-blue-100",
            hex: "#bfdbfe",
        },
        {
            id: "pink",
            name: "Hồng",
            class: "bg-pink-200 dark:bg-pink-900/50 text-pink-900 dark:text-pink-100",
            hex: "#fbcfe8",
        },
        {
            id: "orange",
            name: "Cam",
            class: "bg-orange-200 dark:bg-orange-900/50 text-orange-900 dark:text-orange-100",
            hex: "#fed7aa",
        },
    ];
    let currentColor = $state(highlightColors[0]);
    let contextMenu = $state({
        show: false,
        x: 0,
        y: 0,
        target: null,
        selection: null,
    });

    let totalQuestions = $derived(
        test ? test.questions.reduce((sum, g) => sum + g.items.length, 0) : 0,
    );

    function itemOffset(groupIndex) {
        if (!test) return 0;
        return test.questions
            .slice(0, groupIndex)
            .reduce((sum, g) => sum + g.items.length, 0);
    }

    import { PUBLIC_API_URL } from "$env/static/public";
    async function fetchTest() {
        const id = page.params.id;
        loading = true;
        try {
            const res = await fetch(`${PUBLIC_API_URL}/ielts/reading/${id}`);
            if (!res.ok) throw new Error("Could not fetch test");
            const data = await res.json();
            if (data && data.questions) {
                test = data;
                timeLeft = (test.time_limit || 60) * 60;
                startTimer();
            }
        } catch (e) {
            console.error("Fetch Error:", e);
        } finally {
            loading = false;
        }
    }

    function startTimer() {
        if (timer) clearInterval(timer);
        timer = setInterval(() => {
            if (timeLeft > 0 && !submitted) {
                timeLeft--;
            } else {
                clearInterval(timer);
                if (timeLeft === 0 && !submitted) {
                    handleSubmit();
                }
            }
        }, 1000);
    }

    function formatTime(seconds) {
        const m = Math.floor(seconds / 60);
        const s = seconds % 60;
        return `${m.toString().padStart(2, "0")}:${s.toString().padStart(2, "0")}`;
    }

    function applyHighlight(colorClass = null) {
        const selection = window.getSelection();
        let range;

        if (contextMenu.selection) {
            range = contextMenu.selection;
        } else if (selection.rangeCount > 0) {
            range = selection.getRangeAt(0);
        }

        if (!range || range.collapsed) return;

        // If we are changing color of an existing highlight
        if (contextMenu.target && !contextMenu.selection) {
            contextMenu.target.className = `${colorClass || currentColor.class} rounded-sm px-1 selection:bg-transparent transition-colors`;
            closeContextMenu();
            return;
        }

        // Check containment
        if (
            passageElement &&
            !passageElement.contains(range.commonAncestorContainer)
        ) {
            let node = range.commonAncestorContainer;
            let isInside = false;
            while (node) {
                if (node === passageElement) {
                    isInside = true;
                    break;
                }
                node = node.parentNode;
            }
            if (!isInside) return;
        }

        const span = document.createElement("span");
        const activeColor = colorClass || currentColor.class;
        span.className = `${activeColor} rounded-sm px-1 selection:bg-transparent transition-colors`;
        span.dataset.highlight = "true";

        try {
            range.surroundContents(span);
        } catch (e) {
            try {
                const content = range.extractContents();
                span.appendChild(content);
                range.insertNode(span);
            } catch (err) {
                console.error("Highlight failed:", err);
            }
        }

        selection.removeAllRanges();
        closeContextMenu();
    }

    function removeHighlight(el) {
        if (!el) return;
        const parent = el.parentNode;
        while (el.firstChild) parent.insertBefore(el.firstChild, el);
        parent.removeChild(el);
        closeContextMenu();
    }

    function removeHighlightsInRange() {
        if (!contextMenu.selection || !passageElement) return;

        const highlights = passageElement.querySelectorAll(
            '[data-highlight="true"]',
        );
        highlights.forEach((h) => {
            if (contextMenu.selection.intersectsNode(h)) {
                const parent = h.parentNode;
                while (h.firstChild) parent.insertBefore(h.firstChild, h);
                parent.removeChild(h);
            }
        });
        closeContextMenu();
    }

    function clearHighlights() {
        if (!passageElement) return;
        if (!confirm("Xóa tất cả highlights?")) return;
        const highlights = passageElement.querySelectorAll(
            '[data-highlight="true"]',
        );
        highlights.forEach((h) => {
            const parent = h.parentNode;
            while (h.firstChild) parent.insertBefore(h.firstChild, h);
            parent.removeChild(h);
        });
        closeContextMenu();
    }

    function hasHighlightsInRange(range) {
        if (!range || !passageElement) return false;
        const highlights = passageElement.querySelectorAll(
            '[data-highlight="true"]',
        );
        for (let h of highlights) {
            if (range.intersectsNode(h)) return true;
        }
        return false;
    }

    function handleContextMenu(e) {
        // Block browser menu immediately
        e.preventDefault();
        e.stopPropagation();

        const selection = window.getSelection();
        const hasSelection = selection && selection.toString().length > 0;
        const clickedHighlight =
            e.target instanceof Element
                ? e.target.closest('[data-highlight="true"]')
                : null;

        contextMenu = {
            show: true,
            x: e.clientX,
            y: e.clientY,
            target: clickedHighlight,
            selection:
                hasSelection && selection.rangeCount > 0
                    ? selection.getRangeAt(0).cloneRange()
                    : null,
        };
    }

    function closeContextMenu() {
        contextMenu.show = false;
    }

    $effect(() => {
        window.addEventListener("contextmenu", handleContextMenu, {
            capture: true,
        });
        return () =>
            window.removeEventListener("contextmenu", handleContextMenu, {
                capture: true,
            });
    });

    $effect(() => {
        const handleClickOutside = () => {
            if (contextMenu.show) closeContextMenu();
        };
        window.addEventListener("click", handleClickOutside);
        return () => window.removeEventListener("click", handleClickOutside);
    });

    function handleSubmit() {
        if (submitted) return;
        if (!confirm("Xác nhận nộp bài?")) return;
        submitted = true;
    }

    onMount(fetchTest);
    onDestroy(() => {
        if (timer) clearInterval(timer);
    });

    $effect(() => {
        const handleKeyDown = (e) => {
            if (e.ctrlKey && e.key === "h") {
                e.preventDefault();
                applyHighlight();
            }
        };
        window.addEventListener("keydown", handleKeyDown);
        return () => window.removeEventListener("keydown", handleKeyDown);
    });
</script>

<div
    class="fixed inset-0 z-[500] bg-background flex flex-col overflow-hidden font-sans"
>
    <!-- Clean Header -->
    <header
        class="h-16 border-b px-6 flex items-center justify-between bg-card shrink-0"
    >
        <div class="flex items-center gap-4">
            <button
                onclick={() => (window.location.href = "/reading")}
                class="p-2 hover:bg-muted rounded-full transition-colors"
                aria-label="Back"
            >
                <ArrowLeft class="h-5 w-5" />
            </button>
            <div class="flex items-center gap-2">
                <BookOpen class="h-5 w-5 text-primary" />
                <h1 class="font-bold truncate max-w-[300px]">
                    {test?.title || "Đang tải..."}
                </h1>
            </div>
        </div>

        {#if test && !loading}
            <div class="flex items-center gap-6">
                <div
                    class="flex items-center gap-3 px-4 py-2 bg-muted rounded-full border"
                >
                    <Clock
                        class="h-4 w-4 {timeLeft < 300
                            ? 'text-red-500 animate-pulse'
                            : 'text-muted-foreground'}"
                    />
                    <span
                        class="font-mono font-bold {timeLeft < 300
                            ? 'text-red-500'
                            : ''}"
                    >
                        {formatTime(timeLeft)}
                    </span>
                </div>
                <Button
                    variant="default"
                    onclick={handleSubmit}
                    class="font-bold px-6 h-9"
                >
                    Nộp bài
                </Button>
            </div>
        {/if}
    </header>

    {#if loading}
        <div class="flex-1 flex items-center justify-center">
            <div class="flex flex-col items-center gap-4">
                <div
                    class="w-12 h-12 border-4 border-primary border-t-transparent rounded-full animate-spin"
                ></div>
                <p
                    class="text-sm font-medium animate-pulse text-muted-foreground"
                >
                    Đang chuẩn bị đề thi...
                </p>
            </div>
        </div>
    {:else if test}
        <main class="flex-1 flex overflow-hidden">
            <!-- Left: Passage Container -->
            <div
                class="flex-1 overflow-y-auto p-12 custom-scrollbar selection:bg-primary/30"
            >
                <div class="max-w-3xl mx-auto space-y-10">
                    <div class="space-y-4">
                        <h2 class="text-4xl font-extrabold tracking-tight">
                            {test.title}
                        </h2>
                        <div class="flex gap-2">
                            <Badge
                                variant="outline"
                                class="rounded-full shadow-sm"
                                >{test.topic}</Badge
                            >
                            <Badge
                                variant="secondary"
                                class="rounded-full shadow-sm"
                                >{test.difficulty}</Badge
                            >
                        </div>
                    </div>

                    <div
                        bind:this={passageElement}
                        class="passage-content prose prose-zinc dark:prose-invert max-w-none text-lg leading-relaxed antialiased"
                    >
                        {@html test.content}
                    </div>
                </div>
            </div>

            <!-- Context Menu -->
            {#if contextMenu.show}
                <div
                    class="fixed z-[1000] bg-popover border rounded-xl shadow-2xl p-1.5 min-w-[220px] animate-in fade-in zoom-in duration-150"
                    style="left: {contextMenu.x}px; top: {contextMenu.y}px;"
                    onclick={(e) => e.stopPropagation()}
                >
                    {#if contextMenu.target || contextMenu.selection}
                        <div
                            class="px-3 py-1.5 text-[10px] font-extrabold text-muted-foreground uppercase tracking-widest flex items-center justify-between"
                        >
                            <span
                                >{contextMenu.target
                                    ? "Đã Highlight"
                                    : "Lựa chọn"}</span
                            >
                        </div>

                        <div
                            class="px-3 py-1 text-xs text-muted-foreground font-medium mb-1"
                        >
                            Màu sắc:
                        </div>
                        <div class="grid grid-cols-5 gap-1.5 px-3 pb-3 pt-1">
                            {#each highlightColors as color}
                                <button
                                    class="w-8 h-8 rounded-full border border-black/10 hover:scale-110 transition-transform flex items-center justify-center relative shadow-sm"
                                    style="background-color: {color.hex}"
                                    title={color.name}
                                    onclick={() => applyHighlight(color.class)}
                                >
                                    {#if contextMenu.target ? contextMenu.target.className.includes(color.class) : currentColor.id === color.id}
                                        <div
                                            class="absolute -top-1 -right-1 w-3.5 h-3.5 bg-primary rounded-full border-2 border-white flex items-center justify-center"
                                        >
                                            <Check class="h-2 w-2 text-white" />
                                        </div>
                                    {/if}
                                </button>
                            {/each}
                        </div>

                        <Separator class="my-1" />

                        {#if contextMenu.target && !contextMenu.selection}
                            <button
                                class="w-full flex items-center gap-3 px-3 py-2 text-sm text-destructive hover:bg-destructive/10 rounded-lg transition-colors font-semibold"
                                onclick={() =>
                                    removeHighlight(contextMenu.target)}
                            >
                                <X class="h-4 w-4" />
                                <span>Xóa highlight này</span>
                            </button>
                        {:else if contextMenu.selection}
                            <button
                                class="w-full flex items-center gap-3 px-3 py-2.5 text-sm hover:bg-muted rounded-lg transition-colors font-semibold"
                                onclick={() =>
                                    applyHighlight(currentColor.class)}
                            >
                                <Highlighter class="h-4 w-4 text-primary" />
                                <span>Highlight vùng chọn</span>
                            </button>

                            {#if hasHighlightsInRange(contextMenu.selection)}
                                <button
                                    class="w-full flex items-center gap-3 px-3 py-2 text-sm text-destructive hover:bg-destructive/10 rounded-lg transition-colors font-semibold"
                                    onclick={removeHighlightsInRange}
                                >
                                    <X class="h-4 w-4" />
                                    <span>Xóa highlight trong vùng chọn</span>
                                </button>
                            {/if}
                        {/if}

                        <Separator class="my-1 text-muted/30" />
                    {/if}

                    <button
                        class="w-full flex items-center gap-3 px-3 py-2 text-sm text-muted-foreground hover:bg-muted rounded-lg transition-colors font-medium"
                        onclick={clearHighlights}
                    >
                        <TrashIcon class="h-4 w-4" />
                        <span>Xóa tất cả highlight</span>
                    </button>
                </div>
            {/if}

            <!-- Right: Questions Container -->
            <div
                class="w-[500px] xl:w-[600px] bg-muted/20 border-l overflow-y-auto p-8 custom-scrollbar"
            >
                <div class="space-y-12">
                    {#each test.questions as group, gIndex}
                        <div
                            class="space-y-8 bg-card border rounded-2xl p-8 shadow-sm"
                        >
                            <div
                                class="inline-flex items-center px-2 py-0.5 bg-primary/10 text-primary text-[10px] font-bold uppercase tracking-widest rounded"
                            >
                                Questions {itemOffset(gIndex) + 1} - {itemOffset(
                                    gIndex,
                                ) + group.items.length}
                            </div>
                            <p
                                class="text-sm font-medium italic text-muted-foreground leading-relaxed border-l-2 pl-4"
                            >
                                {group.instructions}
                            </p>

                            <div class="space-y-10">
                                {#each group.items as item, iIndex}
                                    {@const qNum =
                                        itemOffset(gIndex) + iIndex + 1}
                                    <div class="space-y-4 group" id="q-{qNum}">
                                        <div class="flex gap-4">
                                            <span
                                                class="flex-shrink-0 w-8 h-8 rounded-lg bg-primary/10 text-primary border border-primary/20 flex items-center justify-center font-bold text-sm shadow-sm transition-all group-hover:bg-primary group-hover:text-primary-foreground group-hover:scale-110"
                                            >
                                                {qNum}
                                            </span>
                                            <div class="flex-1 space-y-4 pt-1">
                                                <p
                                                    class="font-bold text-[16px] leading-snug"
                                                >
                                                    {item.q}
                                                </p>

                                                {#if group.type === "multiple_choice"}
                                                    <div class="grid gap-2">
                                                        {#each item.options as opt, oIndex}
                                                            {@const letter =
                                                                String.fromCharCode(
                                                                    65 + oIndex,
                                                                )}
                                                            <label
                                                                class="flex items-center gap-3 p-3 rounded-xl border bg-background hover:border-primary/50 cursor-pointer transition-all {answers[
                                                                    `${gIndex}-${iIndex}`
                                                                ] === letter
                                                                    ? 'border-primary ring-1 ring-primary'
                                                                    : 'hover:bg-accent/50'}"
                                                            >
                                                                <input
                                                                    type="radio"
                                                                    value={letter}
                                                                    bind:group={
                                                                        answers[
                                                                            `${gIndex}-${iIndex}`
                                                                        ]
                                                                    }
                                                                    disabled={submitted}
                                                                    class="sr-only"
                                                                />
                                                                <span
                                                                    class="w-6 h-6 rounded-full border flex items-center justify-center text-xs font-bold {answers[
                                                                        `${gIndex}-${iIndex}`
                                                                    ] === letter
                                                                        ? 'bg-primary text-primary-foreground border-primary'
                                                                        : 'bg-muted text-muted-foreground'}"
                                                                >
                                                                    {letter}
                                                                </span>
                                                                <span
                                                                    class="text-sm font-medium"
                                                                    >{opt}</span
                                                                >
                                                            </label>
                                                        {/each}
                                                    </div>
                                                {:else if group.type === "true_false_not_given"}
                                                    <div
                                                        class="flex flex-wrap gap-2"
                                                    >
                                                        {#each ["True", "False", "Not Given"] as val}
                                                            <button
                                                                onclick={() =>
                                                                    (answers[
                                                                        `${gIndex}-${iIndex}`
                                                                    ] = val)}
                                                                disabled={submitted}
                                                                class="px-5 py-2 rounded-full border text-xs font-bold transition-all {answers[
                                                                    `${gIndex}-${iIndex}`
                                                                ] === val
                                                                    ? 'bg-primary text-primary-foreground border-primary'
                                                                    : 'bg-background hover:border-primary/50 text-muted-foreground hover:bg-accent'}"
                                                            >
                                                                {val}
                                                            </button>
                                                        {/each}
                                                    </div>
                                                {:else}
                                                    <Input
                                                        bind:value={
                                                            answers[
                                                                `${gIndex}-${iIndex}`
                                                            ]
                                                        }
                                                        placeholder="Nhập câu trả lời..."
                                                        disabled={submitted}
                                                        class="h-11 bg-background focus:ring-primary shadow-sm"
                                                    />
                                                {/if}

                                                {#if submitted}
                                                    <div
                                                        class="mt-4 flex items-center gap-3 p-3 rounded-lg {answers[
                                                            `${gIndex}-${iIndex}`
                                                        ] === item.answer
                                                            ? 'bg-emerald-500/10 border-emerald-500/20'
                                                            : 'bg-destructive/10 border-destructive/20'} border"
                                                    >
                                                        {#if answers[`${gIndex}-${iIndex}`] === item.answer}
                                                            <Badge
                                                                class="bg-emerald-500 text-white uppercase text-[10px] rounded-full"
                                                                >Đúng</Badge
                                                            >
                                                        {:else}
                                                            <Badge
                                                                variant="destructive"
                                                                class="uppercase text-[10px] rounded-full"
                                                                >Sai</Badge
                                                            >
                                                            <div
                                                                class="text-xs"
                                                            >
                                                                <span
                                                                    class="text-muted-foreground font-medium"
                                                                    >Đáp án:</span
                                                                >
                                                                <span
                                                                    class="ml-1 font-bold text-emerald-600"
                                                                    >{item.answer}</span
                                                                >
                                                            </div>
                                                        {/if}
                                                    </div>
                                                {/if}
                                            </div>
                                        </div>
                                    </div>
                                {/each}
                            </div>
                        </div>
                    {/each}
                </div>
            </div>
        </main>

        <!-- Question Navigation -->
        <footer
            class="h-20 bg-background border-t flex items-center px-8 gap-8 shrink-0"
        >
            <div
                class="flex items-center gap-4 border-r pr-8 text-[10px] font-bold text-muted-foreground uppercase tracking-widest shrink-0"
            >
                <div class="flex items-center gap-2">
                    <div
                        class="w-3 h-3 rounded-sm bg-primary border shadow-sm"
                    ></div>
                    <span>Đã làm</span>
                </div>
                <div class="flex items-center gap-2">
                    <div
                        class="w-3 h-3 rounded-sm bg-muted border shadow-sm"
                    ></div>
                    <span>Trống</span>
                </div>
            </div>

            <div
                class="flex-1 flex items-center gap-2 overflow-x-auto py-2 custom-scrollbar-h"
            >
                {#each Array(totalQuestions) as _, idx}
                    {@const qNum = idx + 1}
                    {@const isAnswered = Object.values(answers).some(
                        (v, i) => v !== undefined && v !== "" && i === idx,
                    )}
                    <button
                        class="w-10 h-10 shrink-0 flex items-center justify-center font-bold text-xs rounded-xl border transition-all shadow-sm
                        {answers[Object.keys(answers)[idx]]
                            ? 'bg-primary text-primary-foreground border-primary hover:scale-105'
                            : 'bg-muted/50 text-muted-foreground hover:bg-muted'}"
                        onclick={() => {
                            const el = document.getElementById(`q-${qNum}`);
                            if (el)
                                el.scrollIntoView({
                                    behavior: "smooth",
                                    block: "center",
                                });
                        }}
                    >
                        {qNum}
                    </button>
                {/each}
            </div>
        </footer>
    {/if}
</div>

<style>
    :global(body) {
        overflow: hidden;
    }

    .custom-scrollbar::-webkit-scrollbar {
        width: 6px;
    }
    .custom-scrollbar::-webkit-scrollbar-track {
        background: transparent;
    }
    .custom-scrollbar::-webkit-scrollbar-thumb {
        background: hsl(var(--muted-foreground) / 0.2);
        border-radius: 99px;
    }
    .custom-scrollbar::-webkit-scrollbar-thumb:hover {
        background: hsl(var(--muted-foreground) / 0.4);
    }

    .custom-scrollbar-h::-webkit-scrollbar {
        height: 4px;
    }
    .custom-scrollbar-h::-webkit-scrollbar-track {
        background: transparent;
    }
    .custom-scrollbar-h::-webkit-scrollbar-thumb {
        background: hsl(var(--muted-foreground) / 0.2);
        border-radius: 99px;
    }

    :global(.passage-content p) {
        margin-bottom: 1.5rem;
    }
</style>
