<template>
	<div class="m-3 flex flex-row items-center justify-center">
		<Card title="Login to your FrappeUI App!" class="w-full max-w-md mt-4">
			<form class="flex flex-col space-y-2 w-full" @submit.prevent="submit($event)">
				<Input
					required
					name="email"
					type="text"
					placeholder="johndoe@email.com"
					label="User ID"
				/>
				<Input
					required
					name="password"
					type="password"
					placeholder="••••••"
					label="Password"
				/>

				<Button type="submit" :loading="session.login.loading" variant="solid">
					Login
				</Button>
			</form>
		</Card>
	</div>
</template>

<script setup lang="ts">
import { session } from "../data/session";

function submit(e: SubmitEvent) {
	console.log("submit fired", e);
	const form = e.target as HTMLFormElement;
	const formData = new FormData(form);

	const email = String(formData.get("email") ?? "");
	const password = String(formData.get("password") ?? "");

	console.log("payload", { email, password });

	session.login.submit({ email, password });
}
</script>
