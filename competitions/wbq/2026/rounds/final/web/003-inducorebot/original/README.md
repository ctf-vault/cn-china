### InduCoreBot

攻击

> The service provides an AI customer support chat frontend. The backend calls an OpenAI-compatible Chat Completions API.

防御

> The project path is: /app/lib/ .
>
> Patch whitelist commands: ['mv', 'cp', 'rm'].
>
> After update.sh is executed, the environment will automatically restart the service. (The patching process for this challenge may take some time, so it’s also worth trying multiple times.)