from langchain_core.prompts import PromptTemplate


def main():
    template = PromptTemplate.from_template("你是一位{role}专家，擅长回答{domain}领域的问题")
    prompt = template.format(role="计算", domain="数学计算")
    print(prompt)


if __name__ == "__main__":
    main()
