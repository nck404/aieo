<script>
    import { Dialog as DialogPrimitive } from "bits-ui";
    import { fly, scale, fade } from "svelte/transition";
    import { cubicOut } from "svelte/easing";
    import { X } from "lucide-svelte";
    import { cn } from "$lib/utils.js";
    import DialogOverlay from "./dialog-overlay.svelte";
    import Portal from "./dialog-portal.svelte";

    let {
        ref = $bindable(null),
        class: className,
        portalProps,
        children,
        ...restProps
    } = $props();
</script>

<Portal {...portalProps}>
    <DialogOverlay />
    <DialogPrimitive.Content
        bind:this={ref}
        class={cn(
            "bg-background/95 backdrop-blur-xl fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border p-8 shadow-2xl sm:rounded-3xl md:w-full",
            // High-performance CSS Animations
            "transition-all duration-500 ease-out",
            "data-[state=open]:animate-in data-[state=open]:fade-in data-[state=open]:zoom-in-95 data-[state=open]:slide-in-from-bottom-12",
            "data-[state=closed]:animate-out data-[state=closed]:fade-out data-[state=closed]:zoom-out-95 data-[state=closed]:slide-out-to-bottom-12",
            className,
        )}
        {...restProps}
    >
        {@render children?.()}
        <DialogPrimitive.Close
            class="ring-offset-background focus:ring-ring data-[state=open]:bg-accent data-[state=open]:text-muted-foreground absolute right-4 top-4 rounded-sm opacity-70 transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-offset-2 disabled:pointer-events-none"
        >
            <X class="h-4 w-4" />
            <span class="sr-only">Close</span>
        </DialogPrimitive.Close>
    </DialogPrimitive.Content>
</Portal>
