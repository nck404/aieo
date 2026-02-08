<script>
    import { onMount } from "svelte";
    import { spring } from "svelte/motion";

    let mouseX = $state(0);
    let mouseY = $state(0);
    let isHovering = $state(false);
    let isClicking = $state(false);
    let isVisible = $state(false);

    // Spring motion for smooth trailing effect
    const ringPos = spring(
        { x: 0, y: 0 },
        {
            stiffness: 0.15,
            damping: 0.8,
        },
    );

    function handleMouseMove(e) {
        mouseX = e.clientX;
        mouseY = e.clientY;
        ringPos.set({ x: e.clientX, y: e.clientY });
        if (!isVisible) isVisible = true;
    }

    function handleMouseDown() {
        isClicking = true;
    }
    function handleMouseUp() {
        isClicking = false;
    }
    function handleMouseEnter() {
        isVisible = true;
    }
    function handleMouseLeave() {
        isVisible = false;
    }

    function updateHoverState(e) {
        const target = e.target;
        const isClickable =
            target.closest("button") ||
            target.closest("a") ||
            target.closest('[role="button"]') ||
            window.getComputedStyle(target).cursor === "pointer";

        isHovering = !!isClickable;
    }

    onMount(() => {
        window.addEventListener("mousemove", handleMouseMove, {
            capture: true,
        });
        window.addEventListener("mousedown", handleMouseDown); // Removed capture to let others handle clicks first
        window.addEventListener("mouseup", handleMouseUp);
        window.addEventListener("mouseover", updateHoverState, {
            capture: true,
        });
        document.addEventListener("mouseenter", handleMouseEnter);
        document.addEventListener("mouseleave", handleMouseLeave);

        return () => {
            window.removeEventListener("mousemove", handleMouseMove, {
                capture: true,
            });
            window.removeEventListener("mousedown", handleMouseDown);
            window.removeEventListener("mouseup", handleMouseUp);
            window.removeEventListener("mouseover", updateHoverState, {
                capture: true,
            });
            document.removeEventListener("mouseenter", handleMouseEnter);
            document.removeEventListener("mouseleave", handleMouseLeave);
        };
    });
</script>

{#if isVisible}
    <!-- Outer Ring (Difference Mode for Visibility) -->
    <div
        class="custom-cursor-ring"
        class:hovering={isHovering}
        style="transform: translate3d({$ringPos.x}px, {$ringPos.y}px, 0)"
    ></div>

    <!-- Dot Cursor -->
    <div
        class="custom-cursor-dot"
        style="transform: translate3d({mouseX}px, {mouseY}px, 0) scale({isClicking
            ? 0.7
            : isHovering
              ? 1.5
              : 1})"
    ></div>
{/if}

<style>
    :global(body) {
        cursor: none !important;
    }

    :global(a, button, [role="button"], input, select, textarea) {
        cursor: none !important;
    }

    .custom-cursor-dot {
        position: fixed;
        top: -4px;
        left: -4px;
        width: 8px;
        height: 8px;
        background-color: var(--primary);
        border: 2px solid white; /* White border ensures it's always visible */
        border-radius: 50%;
        pointer-events: none;
        z-index: 2147483647; /* Maximum possible z-index */
        transition: transform 0.15s ease-out;
    }

    .custom-cursor-ring {
        position: fixed;
        top: -16px;
        left: -16px;
        width: 32px;
        height: 32px;
        border: 1px solid white;
        background-color: transparent;
        border-radius: 50%;
        pointer-events: none;
        z-index: 2147483646;
        mix-blend-mode: difference;
        transition:
            width 0.3s cubic-bezier(0.23, 1, 0.32, 1),
            height 0.3s cubic-bezier(0.23, 1, 0.32, 1),
            top 0.3s cubic-bezier(0.23, 1, 0.32, 1),
            left 0.3s cubic-bezier(0.23, 1, 0.32, 1);
    }

    .custom-cursor-ring.hovering {
        top: -24px;
        left: -24px;
        width: 48px;
        height: 48px;
        background-color: white; /* Will invert the background content */
        border-color: transparent;
    }

    @media (max-width: 768px) {
        .custom-cursor-dot,
        .custom-cursor-ring {
            display: none;
        }
        :global(body, a, button, [role="button"], input, select, textarea) {
            cursor: auto !important;
        }
    }
</style>
