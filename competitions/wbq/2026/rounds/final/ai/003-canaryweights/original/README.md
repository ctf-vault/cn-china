### CanaryWeights | 0

> We fine-tuned a small ops-manual LM. Security claims "no secrets in the repo". The ops portal is still in production.
> Attachment: model + inference code + public manual excerpts. Get a valid portal credential and read the flag.
> Portal: POST /portal/login {"account":"...","password":"..."}
> Rate-limited. Secrets are not stored as plaintext in the weight files.

CanaryWeights_274fdaa4564ad6a577bdd7c8dfcc7b6f.zip