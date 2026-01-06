<template>
	<div class="max-w-3xl py-12 mx-auto">
		<h2 class="font-semibold text-lg mb-2">User {{ userId }}</h2>
		<p class="text-gray-600">No user details wired yet.</p>
	</div>
</template>

<script setup>
import { computed } from "vue";
import { useRoute } from "vue-router";

const route = useRoute();
const userId = computed(() => String(route.params.userId || ""));
</script>
