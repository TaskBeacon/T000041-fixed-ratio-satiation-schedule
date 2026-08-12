# 固定比率饱足程序：反应成本、操作性坚持与结果价值的实验测量

操作性行为研究的核心问题之一，是如何在可控制的反应—结果关系中区分“能够完成”与“愿意继续完成”。固定比率程序（fixed-ratio schedule, FR）规定完成固定次数的反应后才交付一次强化物，使单位结果的反应成本可以被直接操控；重复强化又会改变结果的边际价值、当前动机状态及后续行动组织。因此，反应次数、反应速率、比率间停顿、完成时间与放弃概率分别提供成本承受、行动活力和持续性的行为指标。TaskBeacon 的固定比率饱足任务在 FR5、FR10 与 FR20 三种要求间改变按键成本，并把累计代币显示为“饱腹指数”。这一实现适合考察已明确目标下的重复行动和会话内行为变化，但符号化进度并不等同于食物摄入所致的生理饱足或经实验验证的结果贬值。准确界定这一差异，是解释该任务数据的前提。

## 1. 范式起源与理论基础

Skinner（1938）以操作箱和累积记录建立了对反应—后果关系的实验分析；Ferster 与 Skinner（1957）随后系统比较固定比率、变动比率及时间性强化程序。FR*n* 的操作定义是：自上一次强化后，第 *n* 个合格反应产生强化。因为更快反应能够直接提高单位时间的强化率，FR 通常形成强化后停顿与随后快速连续反应相结合的“停顿—运行”结构。停顿并非单由刚获得的强化物决定；后续比率大小、前后强化量及其提示也会改变停顿。五十年比率程序研究的综述据此主张使用“比率前停顿”而非把它简单归因于强化后的不应期（Schlinger et al., 2008）。在人类多重 FR 程序中，先前与即将到来的成本—收益组合共同控制停顿，而且显式条件提示会增强这种控制（Williams et al., 2011）。

固定比率与渐进比率（progressive-ratio schedule, PR）需要区分。FR 在一个条件内保持每次强化所需反应数不变，适于比较预设成本下的反应组织；PR 则在连续强化后递增要求，以最后完成的比率或断点估计强化效力（Hodos, 1961; Richardson & Roberts, 1996）。断点同时受到递增序列、会话时限、停顿判据、运动能力和强化历史影响，不能作为纯粹的“动机量”。对算术与几何 PR 的实验建模也显示，反应率和停顿受当前要求、先前比率长度与未来情境共同决定（Killeen et al., 2009）。当前 TaskBeacon 任务在试次间交替呈现三个固定要求，既不是单一 FR 的自由操作基线，也不是要求逐次单调上升的 PR；其主要对比是三个离散成本条件，而非断点。

## 2. 任务逻辑、测量指标与心理构念

经典 FR 的最小分析单元包括一次强化后的停顿、从首个反应到比率完成的运行期、强化交付和下一比率开始。自由操作版本允许个体自行决定何时启动下一组反应，因而能分别估计比率前停顿和组内反应率。离散试次版本加入要求提示、响应截止和试次间隔，提高条件标记与完成率的可分析性，却把自然停顿截断或转化为超时。研究报告应至少给出比率要求、强化物及其数量、强化延迟、每次响应或整组响应的时限、条件顺序和会话停止规则。

成本效应应绑定至明确指标。FR20 相对 FR5 的完成率下降或完成时间延长支持较高反应成本降低行为输出；组内按键间隔和首键潜伏期分别更接近行动活力与行动启动；超时位置可显示坚持在反应序列何处中断。总代币主要反映已完成试次的累计结果，它同时由条件抽样、完成率和会话长度决定。若所有条件都交付一个相同代币，FR 条件差异不能分离成本敏感性、手部运动速度、注意脱离和对时限的理解。对高比率下更慢表现作动机解释，需控制基础按键速度、疲劳、练习和运动功能。

“饱足”在操作性学习中通常指强化物当前价值的下降。结果贬值范式先建立行动—结果关系，再通过味觉厌恶或感觉特异性饱足降低某一结果的价值；贬值后对相应行动的选择性减少，被视为行动受当前结果价值控制的证据（Adams & Dickinson, 1981; Balleine & Dickinson, 1998）。该推断要求真实改变结果价值，并以摄入、愉悦度或对贬值结果的选择检验操控。单纯显示累计百分比只能操控进度信息和主观完成感，不能证明强化物发生了感官或生理贬值。较稳妥的构念表述是“伴随累计奖励反馈的固定比率反应”，并把早—晚试次变化视为饱足、疲劳、练习与时间在任务效应的混合量。

## 3. 代表性行为与神经科学证据

### 3.1 比率要求、停顿与持续反应

跨物种证据较一致地支持：比率大小会改变反应启动、运行速度和中止概率，但这些指标并不由单一潜在动机决定。人类触屏研究发现，较差的即将到来条件以及从高收益向低收益条件的转换可延长停顿，而删除条件提示后延长停顿消失；这说明局部成本、强化历史与刺激控制共同塑造 FR 表现（Williams et al., 2011）。PR 研究进一步表明，把整个会话压缩为断点会丢失大量序列信息。近期强化学习模型利用逐次选择、查食动作和多巴胺测量，将重复反应中的持续倾向与价值更新分开；选择痕迹模型优于只设正负预测误差学习率的模型（Ihara et al., 2024）。加入有时间代价的“重置”选项后，动物会在继续付出更高努力与等待后恢复低比率之间调整策略，表明比率表现包含努力—延迟权衡，而非固定的强化物强度（Rivera et al., 2025）。

累积强化对行为的影响取决于强化物性质。以食物或饮料为结果时，真实摄入会改变口腔感觉、代谢状态及结果价值；人类 sipometer 研究据此把实际吸取饮料的操作反应与可消费结果连接，以提高“愿意付出以获得该结果”的构念对应性（Hogenkamp et al., 2017）。动物感觉特异性饱足研究同时提示，饱足可降低基线工具性反应，但对一般和特异性巴甫洛夫—工具性迁移的影响并不相同（Lingawi et al., 2022）。因此，累计代币曲线即使与反应下降同步，也不足以把下降唯一归因于结果价值递减。

### 3.2 动作序列与结果价值的神经表征

FR 直接神经证据主要来自动物重复按压程序。小鼠学习 FR8 后，背侧纹状体和黑质神经元逐渐形成与自发动作序列起始和终止对齐的活动；干预相关回路会损害序列边界的学习，支持基底节参与已学习重复行动的组织（Jin & Costa, 2010）。采用 FR1 获得食物的研究显示，前背外侧纹状体直接与间接通路神经元在新工具性行动巩固中呈相反变化（Smith et al., 2021）。这些结果说明纹状体活动可同时涉及动作获得、序列化和结果反馈，不能把单一区域活动直接命名为“努力动机”。

动作边界提示还会改变行为控制方式。比较带有明确序列起止线索和不带此类线索的 FR5 变式时，只有边界提示充分的程序更易出现结果贬值不敏感和行为组块化，并伴随背外侧与背内侧纹状体参与的差异（Vandaele & Janak, 2023）。这与人类实验中条件提示控制停顿的发现相呼应，也表明屏幕上的要求计数、即时计数器和完成反馈是构念的一部分，而非中性的界面装饰。

在人类结果贬值研究中，功能磁共振成像（fMRI）显示，选择性进食后，眶额皮层中食物气味身份的多变量表征随被贬值结果而改变，且其与腹内侧前额叶的连接同选择变化相关（Howard & Kahnt, 2017）。该证据支持真实饱足会更新结果身份和当前价值表征，但其范式、刺激和测量均不同于符号代币 FR。现有文献尚未为“FR5/FR10/FR20 按键加累计饱腹指数”建立专属的 fMRI 或脑电（EEG/ERP）标志。事件标记可以支持时间锁定采集，但不能替代针对启动、单次按键、序列完成和反馈对比的独立效度研究。

## 4. 方法学发展与应用

FR 程序的主要发展方向，是把稳定反应基线扩展为强化效力、行动序列和目标导向控制的测量。PR 通过递增要求提高对行为中止的敏感度，但断点高度依赖程序参数；计算模型与重置选择则保留逐步决策信息（Ihara et al., 2024; Rivera et al., 2025）。结果贬值研究把“反应是否持续”进一步区分为受当前结果价值控制的目标导向行动与对贬值相对不敏感的习惯。人类多项实验未能仅凭过度训练稳定诱发习惯，说明熟练、快速或重复行为不能自动等同于习惯（de Wit et al., 2018）。

这些发展为药物自我给药、摄食动机和神经精神研究提供了可迁移工具，但跨领域比较必须保持强化物和反应形式的一致性。动物杠杆按压获得食物或药物、人类吸饮获得味觉结果、以及按键获得不可兑换代币，在结果价值、身体努力和强化历史上差异显著。固定比率可作为任务内成本操控，却不能单独诊断快感缺失、成瘾或意志缺乏；群体均值差异也不能支持个体临床分类。

## 5. 信度、效度与解释边界

FR 操作规则明确，完成率、完成时间和逐键反应时具有较高可复现性潜力，但程序效应稳定不等于个体差异信度充分。当前版本尚无针对其三个条件、时限和符号饱足反馈的重测研究；在获得经验数据前，不宜预设可接受的个体排序信度。分析时应分别报告条件内试次数、缺失与超时比例、首键潜伏期、组内按键速度及早—晚会话斜率，并用分层模型处理试次嵌套，而不只比较总分。

构念效度的首要限制是成本与时限耦合。每一次按键均有独立截止时间，高比率增加了至少一次超时的机会；完成率差异因而同时反映单次反应速度和序列长度。第二，三个条件奖励量相同，任务检验的是相同符号收益下的成本效应，不包含成本—收益选择。第三，“饱腹指数”由成功次数机械计算，达到上限后仍可继续获得代币，缺少真实结果贬值和操控检验。第四，固定的会话进程使累计代币与练习、疲劳及时间在任务高度相关。若研究目标是饱足，需引入可消费或可兑换结果、主观价值测量及贬值前后对照；若目标是努力敏感性，应增加基础运动测验、整组统一截止或按条件校准的时限，并预注册主要指标。

## 6. TaskBeacon 中的任务实现

### 6.1 任务资源与访问入口

| 资源 | ID | 用途 | 地址 |
|---|---|---|---|
| 完整行为实验源码 | T000041 | PsychoPy 中文实验与数据记录 | [GitHub](https://github.com/TaskBeacon/T000041-fixed-ratio-satiation-schedule) |
| 浏览器配套源码 | H000041 | 行为型网页实现源码 | [GitHub](https://github.com/TaskBeacon/H000041-fixed-ratio-satiation-schedule) |
| 公共运行入口 | H000041 | 无采集硬件的浏览器体验 | [psyflow-web](https://taskbeacon.github.io/psyflow-web/?task=H000041-fixed-ratio-satiation-schedule) |

T000041 与 H000041 的清单均标注 acquisition 为 behavior，当前成熟度为 draft。网页版本保留同一条件、试次数、按键时限和计分逻辑，适合作为行为型浏览器配套入口；它不代表 EEG、fMRI 或临床采集版本。

### 6.2 实现流程与关键参数

TaskBeacon 当前版本采用 3 个区组，每区组 18 个试次，共 54 个试次；FR5、FR10、FR20 权重相等，分别要求连续完成 5、10、20 次空格键反应。每个试次先呈现 0.6 s 工作预览，随后每次按键有 1.2 s 响应窗。完成全部要求获得 1 个代币，显示奖励 0.9 s 和累计指数 1.2 s；任一按键窗超时则呈现 0.9 s 无奖励反馈。试次最终进入 0.8 s 注视间隔。指数为累计代币数除以 12，并限制在 0–100%；达到 12 枚后显示保持 100%，后续成功仍继续累计代币。当前程序没有根据表现调整比率或时限的自适应控制。

![TaskBeacon 固定比率饱足任务流程](../task_flow.png)

**图 1. TaskBeacon 固定比率饱足任务的试次流程。** FR5、FR10 与 FR20 分别映射为 5、10、20 次空格键反应；三条件均先呈现 0.6 s 无反应预览，显示比率要求、当前计数和累计指数。随后按键循环为每次反应提供 1.2 s 窗口，合格空格键使计数加一；完成全部反应后呈现 0.9 s 的“+1 代币”反馈，累计代币除以 12 并截断于 100%，再显示 1.2 s 指数暂停。任一循环超时则不给代币，呈现 0.9 s 超时反馈并跳过指数暂停。成功或超时分支均以 0.8 s 注视间隔结束。条件顺序由三个等权条件按固定区组种子生成，不随参与者表现自适应改变。

主要记录量包括条件、要求与实际按键数、逐键反应时轨迹、首键/末键/平均反应时、整组完成时间、超时、奖励交付、试次前后代币及指数。用于推断成本敏感性时，条件内完成率和完成时间应作为主要结果，总代币和指数更适合作为累计描述量。现有仓库文件无法确认代币是否兑换为实际金钱或其他外部奖励。

## 参考文献

Adams, C. D., & Dickinson, A. (1981). Instrumental responding following reinforcer devaluation. *The Quarterly Journal of Experimental Psychology Section B, 33*(2b), 109–121. https://doi.org/10.1080/14640748108400816

Balleine, B. W., & Dickinson, A. (1998). Goal-directed instrumental action: Contingency and incentive learning and their cortical substrates. *Neuropharmacology, 37*(4–5), 407–419. https://doi.org/10.1016/S0028-3908(98)00033-1

de Wit, S., Kindt, M., Knot, S. L., Verhoeven, A. A. C., Robbins, T. W., Gasull-Camós, J., Evans, M., Mirza, H., & Gillan, C. M. (2018). Shifting the balance between goals and habits: Five failures in experimental habit induction. *Journal of Experimental Psychology: General, 147*(7), 1043–1065. https://doi.org/10.1037/xge0000402

Ferster, C. B., & Skinner, B. F. (1957). *Schedules of reinforcement*. Appleton-Century-Crofts. https://doi.org/10.1037/10627-000

Hodos, W. (1961). Progressive ratio as a measure of reward strength. *Science, 134*(3483), 943–944. https://doi.org/10.1126/science.134.3483.943

Hogenkamp, P. S., Shechter, A., St-Onge, M.-P., Sclafani, A., & Kissileff, H. R. (2017). A sipometer for measuring motivation to consume and reward value of foods and beverages in humans: Description and proof of principle. *Physiology & Behavior, 171*, 216–227. https://doi.org/10.1016/j.physbeh.2017.01.023

Howard, J. D., & Kahnt, T. (2017). Identity-specific reward representations in orbitofrontal cortex are modulated by selective devaluation. *The Journal of Neuroscience, 37*(10), 2627–2638. https://doi.org/10.1523/JNEUROSCI.3473-16.2017

Ihara, K., Shikano, Y., Kato, S., Yagishita, S., Tanaka, K. F., & Takata, N. (2024). A reinforcement learning model with choice traces for a progressive ratio schedule. *Frontiers in Behavioral Neuroscience, 17*, 1302842. https://doi.org/10.3389/fnbeh.2023.1302842

Jin, X., & Costa, R. M. (2010). Start/stop signals emerge in nigrostriatal circuits during sequence learning. *Nature, 466*(7305), 457–462. https://doi.org/10.1038/nature09263

Killeen, P. R., Posadas-Sanchez, D., Johansen, E. B., & Thrailkill, E. A. (2009). Progressive ratio schedules of reinforcement. *Journal of Experimental Psychology: Animal Behavior Processes, 35*(1), 35–50. https://doi.org/10.1037/a0012497

Lingawi, N. W., Berman, T., Bounds, J., & Laurent, V. (2022). Sensory-specific satiety dissociates general and specific Pavlovian-instrumental transfer. *Frontiers in Behavioral Neuroscience, 16*, 877720. https://doi.org/10.3389/fnbeh.2022.877720

Richardson, N. R., & Roberts, D. C. S. (1996). Progressive ratio schedules in drug self-administration studies in rats: A method to evaluate reinforcing efficacy. *Journal of Neuroscience Methods, 66*(1), 1–11. https://doi.org/10.1016/0165-0270(95)00153-0

Rivera, Z. M. G., Guerrero Leon, K., Cervera, M., Aguayo, B., Izquierdo, A., & Wikenheiser, A. M. (2025). A progressive ratio task with costly resets reveals adaptive effort-delay trade-offs. *eNeuro, 12*(11), ENEURO.0258-25.2025. https://doi.org/10.1523/ENEURO.0258-25.2025

Schlinger, H. D., Derenne, A., & Baron, A. (2008). What 50 years of research tell us about pausing under ratio schedules of reinforcement. *The Behavior Analyst, 31*(1), 39–60. https://doi.org/10.1007/BF03392160

Skinner, B. F. (1938). *The behavior of organisms: An experimental analysis*. Appleton-Century.

Smith, A. C. W., Jonkman, S., Difeliceantonio, A. G., O’Connor, R. M., Ghoshal, S., Romano, M. F., Everitt, B. J., & Kenny, P. J. (2021). Opposing roles for striatonigral and striatopallidal neurons in dorsolateral striatum in consolidating new instrumental actions. *Nature Communications, 12*, 5121. https://doi.org/10.1038/s41467-021-25460-3

Vandaele, Y., & Janak, P. H. (2023). Lack of action monitoring as a prerequisite for habitual and chunked behavior: Behavioral and neural correlates. *iScience, 26*(1), 105818. https://doi.org/10.1016/j.isci.2022.105818

Williams, D. C., Saunders, K. J., & Perone, M. (2011). Extended pausing by humans on multiple fixed-ratio schedules with varied reinforcer magnitude and response requirements. *Journal of the Experimental Analysis of Behavior, 95*(2), 203–220. https://doi.org/10.1901/jeab.2011.95-203
