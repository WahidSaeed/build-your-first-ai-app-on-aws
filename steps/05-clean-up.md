# Part 5: Clean up (2 min)

Delete what you created so nothing can run up a bill.

- [ ] **Lambda** > your function > **Actions > Delete** (this also removes the Function URL).
- [ ] **IAM** > Roles > the role named `ai-app-role-...` > **Delete**.
- [ ] **CloudWatch** > Log groups > `/aws/lambda/ai-app` > **Delete**.
- [ ] Keep your budget alert on.

Used the scripts? Run `./scripts/cleanup.sh` instead.

Want to keep your app? Keep the function but delete its Function URL (**Configuration > Function URL > Delete**), so nobody else can call it.
