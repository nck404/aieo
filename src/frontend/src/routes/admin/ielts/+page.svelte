<script>
    import { Button } from "$lib/components/ui/button";
    import { Input } from "$lib/components/ui/input";
    import { Textarea } from "$lib/components/ui/textarea";
    import * as Card from "$lib/components/ui/card";
    import * as Tabs from "$lib/components/ui/tabs";
    import { Badge } from "$lib/components/ui/badge";
    import Separator from "$lib/components/ui/separator/separator.svelte";
    import {
        Plus,
        Trash as TrashIcon,
        Save,
        BookOpen,
        Headset,
        Loader2,
        Layers,
    } from "lucide-svelte";
    import { onMount } from "svelte";

    let loading = $state(true);
    let saving = $state(false);
    let readingTests = $state([]);
    let listeningTests = $state([]);
    let activeTab = $state("reading");

    // Form state for current editing test
    let currentTest = $state({
        title: "",
        description: "",
        content: "", // For Reading
        audioUrl: "", // For Listening
        category: "Academic",
        type: "Multiple Choice",
        topic: "General",
        difficulty: "Medium",
        timeLimit: 20,
        questions: [],
        imageUrl: "",
    });

    let editingId = $state(null);

    import { PUBLIC_API_URL } from "$env/static/public";
    async function fetchTests() {
        loading = true;
        try {
            const rRes = await fetch(`${PUBLIC_API_URL}/ielts/reading`);
            readingTests = await rRes.json();

            const lRes = await fetch(`${PUBLIC_API_URL}/ielts/listening`);
            listeningTests = await lRes.json();
        } catch (e) {
            console.error(e);
        } finally {
            loading = false;
        }
    }

    onMount(fetchTests);

    function addQuestionGroup() {
        currentTest.questions = [
            ...currentTest.questions,
            {
                type: "multiple_choice",
                instructions: "Choose the correct answer.",
                items: [{ q: "", options: ["", "", "", ""], answer: "" }],
            },
        ];
    }

    function addQuestionItem(groupIndex) {
        const group = currentTest.questions[groupIndex];
        if (group.type === "multiple_choice") {
            group.items.push({ q: "", options: ["", "", "", ""], answer: "" });
        } else {
            group.items.push({ q: "", answer: "" });
        }
        currentTest.questions = [...currentTest.questions];
    }

    async function handleSave() {
        saving = true;
        const currentToken = localStorage.getItem("auth_token");
        const url = `${PUBLIC_API_URL}/ielts/${activeTab}${editingId ? "/" + editingId : ""}`;
        const method = editingId ? "PUT" : "POST";

        try {
            const res = await fetch(url, {
                method,
                headers: {
                    "Content-Type": "application/json",
                    Authorization: `Bearer ${currentToken}`,
                },
                body: JSON.stringify(currentTest),
            });

            if (res.ok) {
                alert("Saved successfully!");
                resetForm();
                fetchTests();
            } else {
                const err = await res.json();
                alert(err.msg || "Error saving test");
            }
        } catch (e) {
            console.error(e);
            alert("Error saving test");
        } finally {
            saving = false;
        }
    }

    function editTest(test) {
        editingId = test.id;
        currentTest = { ...test };
        if (activeTab === "listening" && !currentTest.audioUrl) {
            currentTest.audioUrl = "";
        }
    }

    function resetForm() {
        editingId = null;
        currentTest = {
            title: "",
            description: "",
            content: "",
            audioUrl: "",
            category: "Academic",
            type: "Multiple Choice",
            topic: "General",
            difficulty: "Medium",
            timeLimit: activeTab === "reading" ? 20 : 30,
            questions: [],
            imageUrl: "",
        };
    }

    async function deleteTest(id) {
        if (!confirm("Are you sure?")) return;
        const currentToken = localStorage.getItem("auth_token");
        try {
            const res = await fetch(
                `${PUBLIC_API_URL}/ielts/${activeTab}/${id}`,
                {
                    method: "DELETE",
                    headers: {
                        Authorization: `Bearer ${currentToken}`,
                    },
                },
            );
            if (res.ok) {
                fetchTests();
            }
        } catch (e) {
            console.error(e);
        }
    }
</script>

<main class="min-h-screen pt-24 pb-12 px-4 bg-slate-50 dark:bg-zinc-950">
    <div class="container mx-auto max-w-6xl">
        <div class="flex items-center justify-between mb-8">
            <h1 class="text-3xl font-bold flex items-center gap-2">
                <BookOpen class="h-8 w-8 text-primary" /> Admin IELTS Lab
            </h1>
            <div class="flex items-center gap-3">
                <Button
                    variant="outline"
                    onclick={() =>
                        (window.location.href = "/admin/vocabulary/flashcards")}
                    class="font-bold border-primary/20 text-primary"
                >
                    <Layers class="h-4 w-4 mr-2" /> Flashcard Management
                </Button>
                <Button
                    variant="outline"
                    onclick={() => (window.location.href = "/")}
                    >Back to Home</Button
                >
            </div>
        </div>

        <Tabs.Root bind:value={activeTab} onValueChange={resetForm}>
            <Tabs.List class="grid w-full grid-cols-2 mb-8">
                <Tabs.Trigger value="reading">Reading Tests</Tabs.Trigger>
                <Tabs.Trigger value="listening">Listening Tests</Tabs.Trigger>
            </Tabs.List>

            <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
                <!-- List Section -->
                <div class="lg:col-span-1 space-y-4">
                    <Card.Root>
                        <Card.Header>
                            <Card.Title
                                class="flex items-center justify-between"
                            >
                                {activeTab === "reading"
                                    ? "Reading List"
                                    : "Listening List"}
                                <Button
                                    size="sm"
                                    variant="ghost"
                                    onclick={resetForm}
                                    ><Plus class="h-4 w-4" /></Button
                                >
                            </Card.Title>
                        </Card.Header>
                        <Card.Content
                            class="max-h-[600px] overflow-y-auto space-y-2"
                        >
                            {#if loading}
                                <div class="flex justify-center p-8">
                                    <Loader2
                                        class="h-8 w-8 animate-spin text-muted-foreground"
                                    />
                                </div>
                            {:else}
                                {#each activeTab === "reading" ? readingTests : listeningTests as test}
                                    <div
                                        class="p-3 rounded-lg border bg-card flex items-center justify-between group hover:border-primary transition-colors"
                                    >
                                        <div class="overflow-hidden">
                                            <p class="font-semibold truncate">
                                                {test.title}
                                            </p>
                                            <p
                                                class="text-xs text-muted-foreground"
                                            >
                                                {test.topic} • {test.difficulty}
                                            </p>
                                        </div>
                                        <div
                                            class="flex gap-1 opacity-0 group-hover:opacity-100 transition-opacity"
                                        >
                                            <Button
                                                size="icon"
                                                variant="ghost"
                                                onclick={() => editTest(test)}
                                                class="h-8 w-8"
                                                ><BookOpen
                                                    class="h-4 w-4"
                                                /></Button
                                            >
                                            <Button
                                                size="icon"
                                                variant="ghost"
                                                onclick={() =>
                                                    deleteTest(test.id)}
                                                class="h-8 w-8 text-destructive"
                                                ><TrashIcon
                                                    class="h-4 w-4"
                                                /></Button
                                            >
                                        </div>
                                    </div>
                                {/each}
                            {/if}
                        </Card.Content>
                    </Card.Root>
                </div>

                <!-- Editor Section -->
                <div class="lg:col-span-2">
                    <Card.Root>
                        <Card.Header>
                            <Card.Title
                                >{editingId
                                    ? "Edit Test"
                                    : "Create New Test"}</Card.Title
                            >
                            <Card.Description
                                >Fill in the details for the {activeTab} test.</Card.Description
                            >
                        </Card.Header>
                        <Card.Content class="space-y-4">
                            <div class="grid grid-cols-2 gap-4">
                                <div class="space-y-2">
                                    <label
                                        for="test-title"
                                        class="text-sm font-medium">Title</label
                                    >
                                    <Input
                                        id="test-title"
                                        bind:value={currentTest.title}
                                        placeholder="Test title..."
                                    />
                                </div>
                                <div class="space-y-2">
                                    <label
                                        for="test-topic"
                                        class="text-sm font-medium">Topic</label
                                    >
                                    <Input
                                        id="test-topic"
                                        bind:value={currentTest.topic}
                                        placeholder="e.g. Technology, Nature..."
                                    />
                                </div>
                            </div>

                            <div class="grid grid-cols-3 gap-4">
                                <div class="space-y-2">
                                    <label
                                        for="test-difficulty"
                                        class="text-sm font-medium"
                                        >Difficulty</label
                                    >
                                    <select
                                        id="test-difficulty"
                                        bind:value={currentTest.difficulty}
                                        class="w-full rounded-md border p-2 bg-background"
                                    >
                                        <option>Easy</option>
                                        <option>Medium</option>
                                        <option>Hard</option>
                                    </select>
                                </div>
                                <div class="space-y-2">
                                    <label
                                        for="test-category"
                                        class="text-sm font-medium"
                                        >Category</label
                                    >
                                    <select
                                        id="test-category"
                                        bind:value={currentTest.category}
                                        class="w-full rounded-md border p-2 bg-background"
                                    >
                                        <option>Academic</option>
                                        <option>General Training</option>
                                    </select>
                                </div>
                                <div class="space-y-2">
                                    <label
                                        for="test-time"
                                        class="text-sm font-medium"
                                        >Time Limit (mins)</label
                                    >
                                    <Input
                                        id="test-time"
                                        type="number"
                                        bind:value={currentTest.timeLimit}
                                    />
                                </div>
                            </div>

                            {#if activeTab === "reading"}
                                <div class="space-y-2">
                                    <label
                                        for="test-content"
                                        class="text-sm font-medium"
                                        >Passage Content (HTML allowed)</label
                                    >
                                    <Textarea
                                        id="test-content"
                                        bind:value={currentTest.content}
                                        rows={10}
                                        placeholder="Paste your reading passage here..."
                                    />
                                </div>
                            {:else}
                                <div class="space-y-2">
                                    <label
                                        for="test-audio"
                                        class="text-sm font-medium"
                                        >Audio URL</label
                                    >
                                    <Input
                                        id="test-audio"
                                        bind:value={currentTest.audioUrl}
                                        placeholder="Direct link to audio file..."
                                    />
                                </div>
                            {/if}

                            <Separator />

                            <div class="space-y-4">
                                <div class="flex items-center justify-between">
                                    <h3 class="text-lg font-bold">Questions</h3>
                                    <Button
                                        size="sm"
                                        variant="outline"
                                        onclick={addQuestionGroup}
                                    >
                                        <Plus class="h-4 w-4 mr-2" /> Add Group
                                    </Button>
                                </div>

                                {#each currentTest.questions as group, gIndex}
                                    <div
                                        class="p-4 rounded-xl border bg-slate-50/50 dark:bg-zinc-900/50 space-y-4"
                                    >
                                        <div class="flex items-center gap-4">
                                            <div class="space-y-2">
                                                <label
                                                    for="group-type"
                                                    class="text-xs font-bold uppercase tracking-wider text-muted-foreground"
                                                    >Type</label
                                                >
                                                <select
                                                    id="group-type"
                                                    bind:value={group.type}
                                                    class="rounded-md border p-1 text-sm bg-background"
                                                >
                                                    <option
                                                        value="multiple_choice"
                                                        >Multiple Choice</option
                                                    >
                                                    <option
                                                        value="true_false_not_given"
                                                        >True/False/Not Given</option
                                                    >
                                                    <option
                                                        value="matching_headings"
                                                        >Matching Headings</option
                                                    >
                                                    <option value="blank_fill"
                                                        >Blank Fill</option
                                                    >
                                                </select>
                                            </div>
                                            <Input
                                                bind:value={group.instructions}
                                                placeholder="Instructions..."
                                                class="flex-1 h-8"
                                            />
                                            <Button
                                                size="icon"
                                                variant="ghost"
                                                onclick={() => {
                                                    currentTest.questions.splice(
                                                        gIndex,
                                                        1,
                                                    );
                                                    currentTest.questions = [
                                                        ...currentTest.questions,
                                                    ];
                                                }}
                                                ><TrashIcon
                                                    class="h-4 w-4 text-destructive"
                                                /></Button
                                            >
                                        </div>

                                        <div class="space-y-2 pl-4 border-l-2">
                                            {#each group.items as item, iIndex}
                                                <div
                                                    class="flex flex-col gap-2 p-2 bg-background rounded-lg border border-dashed"
                                                >
                                                    <div
                                                        class="flex items-center gap-2"
                                                    >
                                                        <span
                                                            class="text-xs font-bold w-6"
                                                            >{iIndex + 1}</span
                                                        >
                                                        <Input
                                                            bind:value={item.q}
                                                            placeholder="Question text..."
                                                            class="h-8 border-none"
                                                        />
                                                        <Button
                                                            size="icon"
                                                            variant="ghost"
                                                            class="h-6 w-6"
                                                            onclick={() => {
                                                                group.items.splice(
                                                                    iIndex,
                                                                    1,
                                                                );
                                                                group.items = [
                                                                    ...group.items,
                                                                ];
                                                            }}
                                                            ><TrashIcon
                                                                class="h-3 w-3"
                                                            /></Button
                                                        >
                                                    </div>

                                                    {#if group.type === "multiple_choice"}
                                                        <div
                                                            class="grid grid-cols-2 gap-2 pl-8"
                                                        >
                                                            {#each item.options as opt, oIndex}
                                                                <div
                                                                    class="flex items-center gap-1"
                                                                >
                                                                    <span
                                                                        class="text-[10px] uppercase font-bold text-muted-foreground"
                                                                        >{String.fromCharCode(
                                                                            65 +
                                                                                oIndex,
                                                                        )}</span
                                                                    >
                                                                    <Input
                                                                        bind:value={
                                                                            item
                                                                                .options[
                                                                                oIndex
                                                                            ]
                                                                        }
                                                                        class="h-7 text-xs"
                                                                    />
                                                                </div>
                                                            {/each}
                                                        </div>
                                                        <div
                                                            class="pl-8 flex items-center gap-2"
                                                        >
                                                            <span
                                                                class="text-xs font-semibold"
                                                                >Answer:</span
                                                            >
                                                            <select
                                                                bind:value={
                                                                    item.answer
                                                                }
                                                                class="text-xs border rounded p-1"
                                                            >
                                                                <option
                                                                    value="A"
                                                                    >A</option
                                                                >
                                                                <option
                                                                    value="B"
                                                                    >B</option
                                                                >
                                                                <option
                                                                    value="C"
                                                                    >C</option
                                                                >
                                                                <option
                                                                    value="D"
                                                                    >D</option
                                                                >
                                                            </select>
                                                        </div>
                                                    {:else}
                                                        <div
                                                            class="pl-8 flex items-center gap-2"
                                                        >
                                                            <span
                                                                class="text-xs font-semibold"
                                                                >Correct Answer:</span
                                                            >
                                                            <Input
                                                                bind:value={
                                                                    item.answer
                                                                }
                                                                class="h-7 text-xs w-48"
                                                                placeholder="e.g. True, or correct word..."
                                                            />
                                                        </div>
                                                    {/if}
                                                </div>
                                            {/each}
                                            <Button
                                                size="sm"
                                                variant="ghost"
                                                class="w-full text-xs h-8"
                                                onclick={() =>
                                                    addQuestionItem(gIndex)}
                                            >
                                                <Plus class="h-3 w-3 mr-1" /> Add
                                                Item
                                            </Button>
                                        </div>
                                    </div>
                                {/each}
                            </div>
                        </Card.Content>
                        <Card.Footer class="flex justify-between border-t p-6">
                            <Button variant="ghost" onclick={resetForm}
                                >Cancel</Button
                            >
                            <Button disabled={saving} onclick={handleSave}>
                                {#if saving}
                                    <Loader2
                                        class="h-4 w-4 mr-2 animate-spin"
                                    />
                                {:else}
                                    <Save class="h-4 w-4 mr-2" />
                                {/if}
                                {editingId ? "Update Test" : "Create Test"}
                            </Button>
                        </Card.Footer>
                    </Card.Root>
                </div>
            </div>
        </Tabs.Root>
    </div>
</main>

<style>
    :global(select) {
        outline: none;
        border: 1px solid var(--border);
        background-color: var(--background);
        border-radius: var(--radius);
        transition-property: color, background-color, border-color,
            text-decoration-color, fill, stroke;
        transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
        transition-duration: 150ms;
    }
    :global(select:focus-visible) {
        outline: 2px solid var(--ring);
        outline-offset: 2px;
    }
</style>
