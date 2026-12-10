$$
\hat{\theta} = \arg\min_{\theta} \sum_{i=1}^{n} \bigl(y_i - x_i^{\top}\theta\bigr)^2 = (X^{\top}X)^{-1}X^{\top}y
$$

| Language | Hello | Thank you | Goodbye |
|---|---|---|---|
| 中文 | 你好 | 謝謝 | 再見 |
| 日本語 | こんにちは | ありがとう | さようなら |
| English | Hello | Thank you | Goodbye |

```mermaid
flowchart LR
  A[Reply] --> B{Math, table or diagram?}
  B -- yes --> C[PNG]
  B -- no --> D[Text]
  C --> E[Discord]
  D --> E
```
