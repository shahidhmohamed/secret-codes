<template>
	<div class="max-w-3xl py-12 mx-auto">
		<h2 class="font-bold text-lg text-red-600 mb-4">Welcome {{ session.user }}!</h2>

		<Button
			theme="gray"
			variant="solid"
			icon-left="code"
			@click="ping.fetch"
			:loading="ping.loading"
		>
			Click to send 'ping' request
		</Button>
		<div>
			{{ ping.data }}
		</div>
		<pre>{{ ping }}</pre>

		<div class="mt-6">
			<h3 class="font-semibold text-base mb-2">Product List</h3>
			<div v-if="productList.loading" class="text-gray-500">Loading products...</div>
			<div v-else-if="productItems.length" class="space-y-1">
				<div
					v-for="(product, index) in productItems"
					:key="product?.name || product?.id || index"
					class="border border-gray-200 rounded px-3 py-2"
				>
					<div class="font-medium">
						{{ product?.name || product?.title || product?.id || product }}
					</div>
					<div v-if="product?.description" class="text-sm text-gray-600">
						{{ product.description }}
					</div>
				</div>
			</div>
			<div v-else-if="productList.data" class="text-gray-500">No products found.</div>
			<div v-else class="text-gray-500">No products loaded yet.</div>
		</div>

		<div class="flex flex-row space-x-2 mt-4">
			<Button @click="showDialog = true">Open Dialog</Button>
			<Button @click="session.logout.submit()">Logout</Button>
		</div>

		<!-- Dialog -->
		<Dialog title="Title" v-model="showDialog"> Dialog content </Dialog>
	</div>
</template>

<script setup>
import { Dialog } from "frappe-ui";
import { createResource } from "frappe-ui";
import { computed, ref } from "vue";
import { session } from "../data/session";

const productList = createResource({
	url: "productlist",
	auto: false,
	method: "GET",
});

const ping = createResource({
	url: "ping",
	auto: true,
	method: "GET",
	onSuccess() {
		productList.fetch();
	},
});

const productItems = computed(() => {
	const data = productList.data;
	if (!data) {
		return [];
	}
	if (Array.isArray(data)) {
		return data;
	}
	if (Array.isArray(data.message)) {
		return data.message;
	}
	if (Array.isArray(data.data)) {
		return data.data;
	}
	return [];
});

const showDialog = ref(false);
</script>
