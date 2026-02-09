<script>
    import {
        vocabulary,
        moveWord,
        updateWord,
        deleteWord,
        addFolder,
        addWord,
        deleteFolder,
    } from "$lib/vocabulary";
    import * as Card from "$lib/components/ui/card";
    import { Button } from "$lib/components/ui/button";
    import { Input } from "$lib/components/ui/input";
    import { Textarea } from "$lib/components/ui/textarea";
    import * as Dialog from "$lib/components/ui/dialog";
    import {
        Folder,
        FileText,
        MoreVertical,
        Trash2,
        Plus,
        GripVertical,
        BookOpen,
        Sparkles,
        Eye,
        X,
        Layers,
    } from "lucide-svelte";
    import { flip } from "svelte/animate";
    import { fade, slide, scale } from "svelte/transition";

    let selectedWord = $state(null);
    let isDialogOpen = $state(false);
    let dragOverFolderId = $state(null);

    function handleDragStart(e, wordId) {
        e.dataTransfer.setData("text/plain", wordId);
        e.dataTransfer.effectAllowed = "move";
    }

    function handleDragOver(e, folderId) {
        e.preventDefault();
        dragOverFolderId = folderId;
    }

    function handleDrop(e, folderId) {
        e.preventDefault();
        const wordId = e.dataTransfer.getData("text/plain");
        moveWord(wordId, folderId);
        dragOverFolderId = null;
    }

    function openWordDetail(word) {
        selectedWord = { ...word };
        isDialogOpen = true;
    }

    function saveWordChanges() {
        if (selectedWord) {
            updateWord(selectedWord.id, {
                word: selectedWord.word,
                definition: selectedWord.definition,
                notes: selectedWord.notes,
            });
            isDialogOpen = false;
        }
    }

    function removeWord(id) {
        deleteWord(id);
        isDialogOpen = false;
    }

    async function addNewFolder() {
        const name = prompt("Nhập tên thư mục mới:");
        if (name) {
            await addFolder(name);
        }
    }

    async function addNewWordInFolder(folderId) {
        const word = prompt("Nhập từ mới:");
        if (word) {
            await addWord(word, folderId);
        }
    }

    async function handleDeleteFolder(folderId, folderName) {
        if (
            confirm(
                `Bạn có chắc chắn muốn xóa thư mục "${folderName}" không? Tất cả từ vựng trong thư mục này cũng sẽ bị xóa.`,
            )
        ) {
            await deleteFolder(folderId);
        }
    }
</script>

<main class="min-h-screen pt-24 pb-12 px-4 bg-background/50">
    <div class="container mx-auto">
        <header
            class="mb-10 flex flex-col md:flex-row md:items-end justify-between gap-6"
        >
            <div>
                <h1 class="text-4xl font-black tracking-tight mb-2">
                    My Vocabulary
                </h1>
                <p class="text-muted-foreground">
                    Kéo thả để sắp xếp từ vựng vào các thư mục.
                </p>
            </div>
            <div class="flex items-center gap-4">
                <Button
                    variant="outline"
                    class="font-extrabold gap-2 border-primary/20 text-primary hover:bg-primary/5 shadow-sm"
                    onclick={() =>
                        (window.location.href = "/vocabulary/flashcards")}
                >
                    <Layers class="h-4 w-4" /> Practice Flashcards
                </Button>
                <div
                    class="flex items-center gap-2 bg-muted/50 p-1 rounded-lg border"
                >
                    <Button variant="ghost" size="sm" class="font-bold"
                        >Board View</Button
                    >
                    <Button
                        variant="ghost"
                        size="sm"
                        class="text-muted-foreground">List View</Button
                    >
                </div>
            </div>
        </header>

        <!-- Notion-style Board -->
        <div
            class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6 items-start"
        >
            {#each $vocabulary.folders as folder}
                <div
                    class="flex flex-col gap-4 p-2 rounded-xl transition-colors duration-200 {dragOverFolderId ===
                    folder.id
                        ? 'bg-primary/5 ring-2 ring-primary/20 ring-dashed'
                        : ''}"
                    ondragover={(e) => handleDragOver(e, folder.id)}
                    ondragleave={() => (dragOverFolderId = null)}
                    ondrop={(e) => handleDrop(e, folder.id)}
                    role="presentation"
                >
                    <!-- Folder Header -->
                    <div class="flex items-center justify-between px-2 py-1">
                        <div class="flex items-center gap-2">
                            <span
                                class="w-3 h-3 rounded-full"
                                style="background-color: {folder.color}"
                            ></span>
                            <h3
                                class="font-bold text-sm uppercase tracking-wider text-muted-foreground"
                            >
                                {folder.name}
                            </h3>
                            <span
                                class="bg-muted px-2 py-0.5 rounded-full text-xs font-bold"
                            >
                                {$vocabulary.words.filter(
                                    (w) => w.folderId === folder.id,
                                ).length}
                            </span>
                        </div>
                        <div class="flex items-center gap-1">
                            <Button
                                variant="ghost"
                                size="icon"
                                class="h-8 w-8 text-muted-foreground hover:text-destructive transition-colors"
                                onclick={() =>
                                    handleDeleteFolder(folder.id, folder.name)}
                            >
                                <Trash2 class="h-4 w-4" />
                            </Button>
                            <Button
                                variant="ghost"
                                size="icon"
                                class="h-8 w-8 text-muted-foreground hover:text-primary transition-colors"
                                onclick={() => addNewWordInFolder(folder.id)}
                            >
                                <Plus class="h-4 w-4" />
                            </Button>
                        </div>
                    </div>

                    <!-- Words in Folder -->
                    <div class="flex flex-col gap-3 min-h-[100px]">
                        {#each $vocabulary.words.filter((w) => w.folderId === folder.id) as word (word.id)}
                            <div
                                animate:flip={{ duration: 300 }}
                                in:scale={{ duration: 200, start: 0.95 }}
                                draggable="true"
                                ondragstart={(e) => handleDragStart(e, word.id)}
                                class="group bg-card border shadow-sm hover:shadow-md hover:border-primary/50 transition-all p-4 rounded-xl cursor-grab active:cursor-grabbing text-left relative overflow-hidden"
                            >
                                <div
                                    class="absolute top-0 left-0 w-1 h-full bg-primary/20 group-hover:bg-primary transition-colors"
                                ></div>
                                <div
                                    class="flex justify-between items-start mb-1"
                                >
                                    <h4 class="font-bold text-lg">
                                        {word.word}
                                    </h4>
                                    <div class="flex items-center gap-1">
                                        <Button
                                            variant="ghost"
                                            size="icon"
                                            class="h-7 w-7 text-muted-foreground hover:text-primary hover:scale-110 active:scale-95 transition-all"
                                            onclick={(e) => {
                                                e.stopPropagation();
                                                openWordDetail(word);
                                            }}
                                        >
                                            <Eye class="h-4 w-4" />
                                        </Button>
                                        <GripVertical
                                            class="h-4 w-4 text-muted-foreground opacity-0 group-hover:opacity-100 transition-opacity"
                                        />
                                    </div>
                                </div>
                                <p
                                    class="text-sm text-muted-foreground line-clamp-2 italic mb-2"
                                >
                                    {word.definition || "Chưa có định nghĩa..."}
                                </p>

                                {#if word.notes}
                                    <div
                                        class="flex items-center gap-1.5 mt-2 py-1 px-2 bg-muted/50 rounded-md w-fit"
                                    >
                                        <FileText
                                            class="h-3 w-3 text-primary"
                                        />
                                        <span
                                            class="text-[10px] font-bold uppercase tracking-tighter opacity-70"
                                            >Has Notes</span
                                        >
                                    </div>
                                {/if}
                            </div>
                        {/each}
                    </div>
                </div>
            {/each}

            <!-- Add Folder Button -->
            <button
                onclick={addNewFolder}
                class="border-2 border-dashed border-muted rounded-xl p-4 flex items-center justify-center gap-2 text-muted-foreground hover:border-primary/30 hover:text-primary transition-all group"
            >
                <Plus
                    class="h-5 w-5 group-hover:scale-110 transition-transform"
                />
                <span class="font-bold">Thêm thư mục</span>
            </button>
        </div>
    </div>
</main>

<!-- Word Detail Dialog (The "Notion" Side Panel / Modal) -->
<Dialog.Root bind:open={isDialogOpen}>
    <Dialog.Content
        class="max-w-xl border-none shadow-2xl p-0 overflow-hidden bg-card"
    >
        {#if selectedWord}
            <div
                in:fly={{ y: 20, duration: 400, delay: 100 }}
                class="p-8 space-y-8"
            >
                <div class="flex justify-between items-start">
                    <div class="space-y-1">
                        <Dialog.Title class="text-4xl font-black"
                            >{selectedWord.word}</Dialog.Title
                        >
                        <div class="flex items-center gap-2">
                            <div
                                class="flex items-center gap-1.5 px-3 py-1 bg-primary/10 text-primary rounded-full text-xs font-bold uppercase tracking-wider"
                            >
                                <Folder class="h-3 w-3" />
                                {$vocabulary.folders.find(
                                    (f) => f.id === selectedWord.folderId,
                                )?.name}
                            </div>
                            <Button
                                variant="outline"
                                size="sm"
                                class="h-7 px-2 text-[10px] font-bold border-primary/20 hover:bg-primary/5"
                                onclick={() => {
                                    // Simulation of AI categorization
                                    const len = selectedWord.word.length;
                                    let targetId = "f1";
                                    if (len > 8)
                                        targetId = "f1"; // Academic
                                    else if (len > 5)
                                        targetId = "f3"; // Work
                                    else targetId = "f2"; // Daily

                                    moveWord(selectedWord.id, targetId);
                                    selectedWord.folderId = targetId;
                                }}
                            >
                                <Sparkles
                                    class="h-3 w-3 mr-1 text-yellow-500"
                                /> AI CATEGORIZE
                            </Button>
                        </div>
                    </div>
                </div>

                <div class="space-y-6">
                    <div class="space-y-3">
                        <label
                            for="definition"
                            class="text-xs font-bold uppercase tracking-widest text-muted-foreground flex items-center gap-2"
                        >
                            <BookOpen class="h-3 w-3" /> Ý nghĩa & Định nghĩa
                        </label>
                        <Textarea
                            id="definition"
                            bind:value={selectedWord.definition}
                            class="text-lg bg-muted/30 border-none focus-visible:ring-1 focus-visible:ring-primary min-h-[120px] resize-none"
                            placeholder="Nhập nghĩa của từ hoặc giải thích..."
                        />
                    </div>

                    <div class="space-y-3">
                        <label
                            for="notes"
                            class="text-xs font-bold uppercase tracking-widest text-muted-foreground flex items-center gap-2"
                        >
                            <FileText class="h-3 w-3" /> Ghi chú & Ví dụ
                        </label>
                        <Textarea
                            id="notes"
                            bind:value={selectedWord.notes}
                            class="bg-muted/30 border-none focus-visible:ring-1 focus-visible:ring-primary min-h-[150px] resize-none"
                            placeholder="Thêm ví dụ thực tế hoặc cách sử dụng..."
                        />
                    </div>
                </div>

                <div class="flex items-center justify-between pt-4 border-t">
                    <Button
                        variant="destructive"
                        size="sm"
                        class="font-bold"
                        onclick={() => removeWord(selectedWord.id)}
                    >
                        <Trash2 class="h-4 w-4 mr-2" /> Xóa từ này
                    </Button>
                    <div class="flex gap-3">
                        <Button
                            variant="ghost"
                            class="font-bold"
                            onclick={() => (isDialogOpen = false)}>Hủy</Button
                        >
                        <Button class="font-bold px-8" onclick={saveWordChanges}
                            >Lưu thay đổi</Button
                        >
                    </div>
                </div>
            </div>
        {/if}
    </Dialog.Content>
</Dialog.Root>

<style>
    :global(.cursor-grab) {
        cursor: grab;
    }
    :global(.cursor-grabbing) {
        cursor: grabbing;
    }
</style>
