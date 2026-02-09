<script>
    import { flashcards } from "$lib/flashcards";
    import { Button } from "$lib/components/ui/button";
    import { Input } from "$lib/components/ui/input";
    import { Textarea } from "$lib/components/ui/textarea";
    import * as Card from "$lib/components/ui/card";
    import {
        Plus,
        Trash,
        Save,
        Edit,
        BookOpen,
        Layers,
        X,
        Trash2,
    } from "lucide-svelte";
    import { reveal } from "$lib/actions";

    import { user } from "$lib/auth";
    import { onMount } from "svelte";

    let selectedTopicId = $state(null);
    let editingCard = $state(null);
    let newTopicName = $state("");

    onMount(() => {
        if (!$user || !$user.is_admin) {
            window.location.href = "/";
        }
    });

    const currentTopic = $derived(
        $flashcards.find((t) => t.id === selectedTopicId),
    );

    function createNewCard() {
        if (!selectedTopicId) return;
        editingCard = { id: null, word: "", definition: "", example: "" };
    }

    function saveCard() {
        if (!selectedTopicId || !editingCard.word) return;

        if (editingCard.id) {
            flashcards.updateCard(selectedTopicId, editingCard.id, editingCard);
        } else {
            flashcards.addCard(
                selectedTopicId,
                editingCard.word,
                editingCard.definition,
                editingCard.example,
            );
        }
        editingCard = null;
    }

    function addTopic() {
        if (newTopicName) {
            flashcards.addTopic(newTopicName);
            newTopicName = "";
        }
    }

    function deleteTopic(id) {
        if (confirm("Xóa chủ đề này? Tất cả cards bên trong sẽ mất.")) {
            flashcards.removeTopic(id);
            if (selectedTopicId === id) selectedTopicId = null;
        }
    }

    function deleteCard(cardId) {
        if (confirm("Xóa card này?")) {
            flashcards.removeCard(selectedTopicId, cardId);
        }
    }

    function startEdit(card) {
        editingCard = { ...card };
    }
</script>

<main class="min-h-screen pt-24 pb-12 px-4 bg-slate-50 dark:bg-zinc-950">
    <div class="container mx-auto max-w-6xl">
        <header class="mb-10 flex items-center justify-between" use:reveal>
            <div class="flex items-center gap-3">
                <div class="p-2 bg-primary/10 rounded-xl text-primary">
                    <Layers class="h-6 w-6" />
                </div>
                <div>
                    <h1 class="text-3xl font-black tracking-tight">
                        Flashcard Management
                    </h1>
                    <p class="text-muted-foreground text-sm">
                        Quản lý các bộ thẻ từ vựng của hệ thống.
                    </p>
                </div>
            </div>
            <Button
                variant="outline"
                onclick={() => (window.location.href = "/admin/ielts")}
                >Back to IELTS Lab</Button
            >
        </header>

        <div class="grid grid-cols-1 lg:grid-cols-4 gap-8">
            <!-- Topics List -->
            <div class="lg:col-span-1 space-y-6">
                <Card.Root>
                    <Card.Header>
                        <Card.Title class="text-lg">Chủ đề</Card.Title>
                    </Card.Header>
                    <Card.Content class="space-y-2">
                        {#each $flashcards as topic}
                            <button
                                class="w-full text-left p-3 rounded-xl border flex items-center justify-between group transition-all
                                {selectedTopicId === topic.id
                                    ? 'bg-primary/10 border-primary ring-1 ring-primary'
                                    : 'bg-card hover:bg-muted/50'}"
                                onclick={() => (selectedTopicId = topic.id)}
                            >
                                <div class="overflow-hidden">
                                    <p class="font-bold truncate text-sm">
                                        {topic.topic}
                                    </p>
                                    <p
                                        class="text-[10px] uppercase font-bold text-muted-foreground"
                                    >
                                        {topic.cards.length} Cards
                                    </p>
                                </div>
                                <Button
                                    variant="ghost"
                                    size="icon"
                                    class="h-7 w-7 opacity-0 group-hover:opacity-100 text-destructive"
                                    onclick={(e) => {
                                        e.stopPropagation();
                                        deleteTopic(topic.id);
                                    }}
                                >
                                    <Trash2 class="h-3.5 w-3.5" />
                                </Button>
                            </button>
                        {/each}

                        <div class="pt-4 space-y-2">
                            <Input
                                placeholder="New topic name..."
                                bind:value={newTopicName}
                                class="h-9 text-sm"
                            />
                            <Button
                                class="w-full h-9 gap-2 font-bold"
                                variant="outline"
                                onclick={addTopic}
                            >
                                <Plus class="h-4 w-4" /> Add Topic
                            </Button>
                        </div>
                    </Card.Content>
                </Card.Root>
            </div>

            <!-- Cards Management -->
            <div class="lg:col-span-3 space-y-6">
                {#if selectedTopicId}
                    <div class="flex items-center justify-between mb-2">
                        <h2 class="text-2xl font-black">
                            {currentTopic.topic} Cards
                        </h2>
                        <Button
                            class="font-bold gap-2 shadow-lg"
                            onclick={createNewCard}
                        >
                            <Plus class="h-4 w-4" /> Create Card
                        </Button>
                    </div>

                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                        {#each currentTopic.cards as card}
                            <Card.Root
                                class="group hover:border-primary/50 transition-all duration-300 relative overflow-hidden"
                            >
                                <Card.Header class="pb-2">
                                    <div
                                        class="flex justify-between items-start"
                                    >
                                        <Card.Title class="text-xl font-bold"
                                            >{card.word}</Card.Title
                                        >
                                        <div class="flex gap-1">
                                            <Button
                                                variant="ghost"
                                                size="icon"
                                                class="h-8 w-8"
                                                onclick={() => startEdit(card)}
                                            >
                                                <Edit class="h-4 w-4" />
                                            </Button>
                                            <Button
                                                variant="ghost"
                                                size="icon"
                                                class="h-8 w-8 text-destructive"
                                                onclick={() =>
                                                    deleteCard(card.id)}
                                            >
                                                <Trash class="h-4 w-4" />
                                            </Button>
                                        </div>
                                    </div>
                                </Card.Header>
                                <Card.Content class="space-y-4">
                                    <div class="space-y-1">
                                        <span
                                            class="text-[10px] font-black uppercase tracking-widest text-muted-foreground"
                                            >Definition</span
                                        >
                                        <p class="text-sm line-clamp-2">
                                            {card.definition}
                                        </p>
                                    </div>
                                    {#if card.example}
                                        <div class="space-y-1">
                                            <span
                                                class="text-[10px] font-black uppercase tracking-widest text-muted-foreground"
                                                >Example</span
                                            >
                                            <p
                                                class="text-sm italic opacity-70"
                                            >
                                                "{card.example}"
                                            </p>
                                        </div>
                                    {/if}
                                </Card.Content>
                            </Card.Root>
                        {/each}
                    </div>
                {:else}
                    <div
                        class="h-full min-h-[400px] flex flex-col items-center justify-center border-2 border-dashed rounded-3xl text-muted-foreground gap-4"
                    >
                        <Layers class="h-12 w-12 opacity-20" />
                        <p class="font-bold">
                            Chọn một chủ đề để bắt đầu quản lý cards.
                        </p>
                    </div>
                {/if}
            </div>
        </div>
    </div>
</main>

{#if editingCard}
    <div
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-background/80 backdrop-blur-sm"
        in:fade
    >
        <Card.Root class="w-full max-w-lg shadow-2xl">
            <Card.Header>
                <div class="flex justify-between items-center">
                    <Card.Title
                        >{editingCard.id ? "Edit Card" : "New Card"}</Card.Title
                    >
                    <Button
                        variant="ghost"
                        size="icon"
                        onclick={() => (editingCard = null)}><X /></Button
                    >
                </div>
            </Card.Header>
            <Card.Content class="space-y-4">
                <div class="space-y-2">
                    <label class="text-sm font-bold">Word / Phrase</label>
                    <Input
                        bind:value={editingCard.word}
                        placeholder="e.g. Dynamic"
                    />
                </div>
                <div class="space-y-2">
                    <label class="text-sm font-bold">Definition</label>
                    <Textarea
                        bind:value={editingCard.definition}
                        placeholder="Meaning..."
                        rows={3}
                    />
                </div>
                <div class="space-y-2">
                    <label class="text-sm font-bold">Example (Optional)</label>
                    <Textarea
                        bind:value={editingCard.example}
                        placeholder="Usage example..."
                        rows={2}
                    />
                </div>
            </Card.Content>
            <Card.Footer class="flex justify-end gap-3 border-t pt-6">
                <Button variant="ghost" onclick={() => (editingCard = null)}
                    >Hủy</Button
                >
                <Button class="font-bold px-8" onclick={saveCard}
                    >Lưu / Tạo</Button
                >
            </Card.Footer>
        </Card.Root>
    </div>
{/if}
