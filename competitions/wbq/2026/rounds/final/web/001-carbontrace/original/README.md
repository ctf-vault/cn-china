### CarbonTrace

攻击

> CarbonTrace is a carbon asset and reward settlement platform designed for new-energy logistics fleets.
>
> The platform has recently introduced a new vehicle data submission workflow. Once submitted data is accepted by the system, the corresponding account receives reward points and may redeem them after meeting the required threshold.
>
> As an ordinary user, you have no access to the vehicle-side secret key material.
>
> Your objective is simple:
>
> Make your wallet balance reach the redemption threshold.

防御

> 修补路径为: ['/opt/carbontrace']
>
> 修补白名单命令: ['cp', 'mv', 'chmod', 'pkill', 'sleep']