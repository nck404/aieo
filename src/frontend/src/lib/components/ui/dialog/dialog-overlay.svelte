<script>
    import { Dialog as DialogPrimitive } from "bits-ui";
    import { fade } from "svelte/transition";
    import { cn } from "$lib/utils.js";

    let { ref = $bindable(null), class: className, ...restProps } = $props();
</script>

<DialogPrimitive.Overlay
    bind:this={ref}
    transition={fade}
    transitionConfig={{ duration: 300 }}
    class={cn("bg-black/80 fixed inset-0 z-50 backdrop-blur-sm", className)}
    {...restProps}
/>
