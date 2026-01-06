<script setup>
import { computed, reactive, ref } from "vue";
import {
	Badge,
	Button,
	FeatherIcon,
	ListHeader,
	ListHeaderItem,
	ListRow,
	ListRowItem,
	ListRows,
	ListSelectBanner,
	ListView,
} from "frappe-ui";

const state = reactive({
	selectable: true,
	showTooltip: true,
	resizeColumn: true,
	emptyState: {
		title: "No records found",
		description: "Create a new record to get started",
		button: {
			label: "New Record",
			variant: "solid",
			onClick: () => console.log("New Record"),
		},
	},
});

// ✅ your required fields (important columns)
const defaultImportantColumns = [
	"batchCode",
	"publicCode",
	"secretCode",
	"status",
	"validateStatus",
	"searchedCount",
	"createdBy",
	"createdDate",
];

// ✅ define ALL possible columns (you can add widths/icons here)
const all_columns = [
	{ label: "Batch Code", key: "batchCode", icon: "hash" },
	{ label: "Public Code", key: "publicCode", icon: "key" },
	{ label: "Secret Code", key: "secretCode", icon: "lock" },
	{ label: "Status", key: "status", icon: "check-circle" },
	{ label: "Validate Status", key: "validateStatus", icon: "shield" },
	{ label: "Searched Count", key: "searchedCount", icon: "search" },
	{ label: "Created By", key: "createdBy", icon: "user" },
	{ label: "Created Date", key: "createdDate", icon: "calendar" },
];

// ✅ only show columns listed in defaultImportantColumns
const custom_columns = computed(() =>
	all_columns.filter((c) => defaultImportantColumns.includes(c.key)),
);

// ✅ example rows for your fields
const custom_rows = ref([
	{
		id: 1,
		batchCode: "B-0001",
		publicCode: "PUB-ABCD",
		secretCode: "SEC-1234",
		status: "Active",
		validateStatus: "Valid",
		searchedCount: 5,
		createdBy: "Admin",
		createdDate: "2026-01-06",
	},
	{
		id: 2,
		batchCode: "B-0002",
		publicCode: "PUB-WXYZ",
		secretCode: "SEC-5678",
		status: "Inactive",
		validateStatus: "Invalid",
		searchedCount: 1,
		createdBy: "Shoeb",
		createdDate: "2026-01-05",
	},
]);

// ✅ optional: badge coloring for status fields
function getBadgeTheme(key, value) {
	if (key === "status") return value === "Active" ? "green" : "red";
	if (key === "validateStatus") return value === "Valid" ? "green" : "red";
	return "gray";
}
</script>

<template>
	<div class="h-full w-full overflow-y-auto p-2">
		<Story :layout="{ type: 'grid', width: '95%' }">
			<Variant title="Custom List">
				<ListView
					class="h-[250px]"
					:columns="custom_columns"
					:rows="custom_rows"
					:options="{
						onRowClick: (row) => console.log(row),
						selectable: state.selectable,
						showTooltip: state.showTooltip,
						resizeColumn: state.resizeColumn,
						emptyState: state.emptyState,
					}"
					row-key="id"
				>
					<ListHeader>
						<ListHeaderItem
							v-for="column in custom_columns"
							:key="column.key"
							:item="column"
						>
							<template #prefix="{ item }">
								<FeatherIcon :name="item.icon" class="h-4 w-4" />
							</template>
						</ListHeaderItem>
					</ListHeader>

					<ListRows>
						<ListRow
							v-for="row in custom_rows"
							:key="row.id"
							v-slot="{ column, item }"
							:row="row"
						>
							<ListRowItem :item="item" :align="column.align">
								<Badge
									v-if="
										column.key === 'status' || column.key === 'validateStatus'
									"
									variant="subtle"
									:theme="getBadgeTheme(column.key, item)"
									size="md"
									:label="String(item)"
								/>
								<span v-else class="text-ink-gray-8">
									{{ item }}
								</span>
							</ListRowItem>
						</ListRow>
					</ListRows>

					<ListSelectBanner>
						<template #actions="{ unselectAll }">
							<div class="flex gap-2">
								<Button variant="ghost" label="Delete" />
								<Button
									variant="ghost"
									label="Unselect all"
									@click="unselectAll"
								/>
							</div>
						</template>
					</ListSelectBanner>
				</ListView>
			</Variant>
		</Story>
	</div>
</template>
