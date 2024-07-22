# Onboarding

Welcome to our project! This document will guide you through the process of setting up your local environment and getting started with our project.

Of course, everything starts with checking out our repo, since you already found the documentation.

```bash
git clone git@github.com:yasir-ysq/ai-study.git
```


## Software Requirements

**Tools needed**:

- docker & docker-compose
- python
- pre-commit package
- `git-crypt` (optional for core-maintainers)
- terragrunt
- terraform

!!! info "Installation on MacOS"

    ```bash
    brew install terraform amazon-ecs-cli terragrunt git-crypt docker pre-commit
    brew install --cask gpg-suite
    ```
## Pre-Commit hooks

We use [pre-commit](https://pre-commit.com/) to ensure that all code committed to the repository
meets a minimum set of quality standards.

Install the hooks included in our repository. Pre-commit will run automatically on each invocation of `git commit`.

```bash
pre-commit install
```

## Local Setup using Docker Compose
1. Make sure you follow this [guide](https://docs.prod.ai-gateway.quantumblack.com/contribute/onboarding/#testing) and have setup your credentials for git-crypt. After you generate your public key core maintainer has to create a PR request and add you so that you will be able to deal with secrets that are used.
2. You will need a classic Personal Access Token (PAT) for the GitHub Container Registry (ghcr.io). Refer to the [GitHub Docs](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) to generate a token.
    - Make sure you have enabled the package scope for the token.
    - Also, ensure you have ticked the SSO checkbox for the token for `mck-internal`.
3. Set the PAT and your GitHub username in a `.env` file in the directory of the `docker-compose.yaml` files.
   They should be set as `GH_CR_PAT` and `GH_USERNAME` respectively in the .env file. See the `.env.example` file for the correct structure
4. Generate code stub for asset api and core api.
   - Go to Root ‘src’ folder and run ‘src/asset-service/scripts/01_generate_boilerplate.sh’ while staying in root src folder. This bootstraps the API and clients using OpenAPI generation.
5. Login to the GitHub Container Registry using the following command:

    ```bash
    make gcr-login
    ```
6. Run the local deployment stack with the following command:

    ```bash
    make run
    ```
7. Review your local Docker containers to make sure they all started successfully.
   - Local Traefik instance: http://localhost:8080/dashboard/#/
   - Local OPA instance: http://localhost:8181/

8. Use postman collection (docs/postman/ai-gateway.postman_collection.json) to invoke local API endpoints


## Testing

To perform local testing cd into `deploy/compose` and use the make command.

1. first make sure to generate the boilerplate as listed in the previous step
2. if not already done, run `make run` again
3. cd into `tavern`, run `make all`
  - to re-run the tests simply run `make test` (avoids re-creating s3 files in the `all` step)

To run the client tests, use the following command:

```bash
make test-clients
```

## Getting access to the core credentials

1. install `git-crypt` on your machine ([link](https://github.com/AGWA/git-crypt))
2. Use the command below to generate a public key:
  ```bash
  gpg --full-generate-key
  ```
3. Once completed, use the following snippet to obtain the public key:
  ```bash
  gpg --export --armor <EMAIL>
  # for macOS users:
  gpg --export --armor <EMAIL> | pbcopy
  ```
4. Share the public key with a core maintainer and ask them to add it to the repo
5. The existing admin can add the public key of the new joiner to the repo with our handy
   [import script](https://github.com/McK-Internal/ai-gateway/blob/main/scripts/import_gpg_key.sh)
6. After the key is merged, pull the changes and unlock
  ```bash
  git-crypt unlock
  ```

---
## Admin Tasks (need to be performed by a core maintainer)

- [ ] Once you have the project setup, you will need to be added to the product team. This can
  be done by following [this link](https://mckinsey.service-now.com/it?id=mck_osa_services&sys_id=69dbaadedbb1989054a85bd05b96192c).
- [ ] Add the new colleagues' PGP key to `git-crypt` (see above)
- [ ] invite to our notion workspace
