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

		<div>{{ ping.data }}</div>
		<pre>{{ ping }}</pre>

		<div class="mt-6">
			<h3 class="font-semibold text-base mb-2">Product List (ERPNext Items)</h3>

			<div v-if="productList.list.loading" class="text-gray-500">Loading products...</div>

			<div v-else-if="productItems.length" class="space-y-1">
				<div
					v-for="(product, index) in productItems"
					:key="product.name || index"
					class="border border-gray-200 rounded px-3 py-2 flex gap-3 items-start"
				>
					<!-- ✅ Product Image -->
					<div
						class="w-12 h-12 rounded overflow-hidden bg-gray-100 flex items-center justify-center shrink-0"
					>
						<img
							v-if="product.image"
							:src="product.image"
							:alt="product.item_name || product.name"
							class="w-full h-full object-cover"
							loading="lazy"
						/>
						<!-- fallback when no image -->
						<div v-else class="text-xs text-gray-400">No Image</div>
					</div>

					<div class="min-w-0">
						<div class="font-medium truncate">
							{{ product.item_name || product.name }}
							<span class="text-gray-500">({{ product.item_code || "-" }})</span>
						</div>

						<div v-if="product.description" class="text-sm text-gray-600 mt-1">
							{{ product.description }}
						</div>
					</div>
				</div>
			</div>

			<div v-else class="text-gray-500">No products found.</div>

			<!-- Debug -->
			<pre class="text-xs mt-4">{{ productList.list }}</pre>
		</div>

		<div class="flex flex-row space-x-2 mt-4">
			<Button @click="showDialog = true">Open Dialog</Button>
			<Button @click="session.logout.submit()">Logout</Button>
		</div>

		<Dialog title="Title" v-model="showDialog"> Dialog content </Dialog>
	</div>
</template>

<script setup lang="ts">
import { Dialog, createListResource, createResource } from "frappe-ui";
import { computed, ref } from "vue";
import { session } from "../data/session";

// ✅ ERPNext Items (products) + image field
const productList = createListResource({
	doctype: "Item",
	fields: ["name", "item_code", "item_name", "description", "image"],
	filters: {
		disabled: 0,
		// Optional:
		// is_sales_item: 1,
	},
	orderBy: "modified desc",
	pageLength: 20,
	auto: true,
});

const productItems = computed(() => productList.list.data || []);

// keep your ping if you want
const ping = createResource({
	url: "ping", // change to dotted method if needed: "secret_codes.api.ping"
	auto: true,
	method: "GET",
	// onSuccess() {
	// 	// You don't really need this since productList is auto:true,
	// 	// but leaving it here as you had it.
	// 	productList.fetch();
	// },
});

const showDialog = ref(false);
</script>
