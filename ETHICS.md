# Ethics & Responsible Use

AI Leak Api Guard is built on principles of responsible disclosure and ethical security research. This document outlines our ethical guidelines and expectations.

## Core Principles

### 1. Do No Harm
- **Never** use discovered keys for any purpose other than reporting
- **Never** access systems or data using leaked credentials
- **Never** share leaked keys publicly or with others
- **Never** exploit vulnerabilities you discover

### 2. Responsible Disclosure
- **Always** report privately using GitHub's vulnerability reporting
- **Always** give maintainers reasonable time to respond (48-72 hours minimum)
- **Never** publicly disclose until the issue is fixed
- **Never** shame or embarrass developers who made mistakes

### 3. Privacy & Confidentiality
- **Never** log, store, or transmit real API keys
- **Never** create databases of leaked keys
- **Never** share information about leaks with third parties
- **Always** treat discovered information as confidential

### 4. Respect & Professionalism
- **Always** be polite and helpful in reports
- **Always** assume good intent from developers
- **Never** be condescending or judgmental
- **Remember** everyone makes mistakes

## What This Tool Is For

✅ **Appropriate Uses:**
- Helping developers discover and fix their own leaks
- Responsible security research
- Educational purposes
- Building awareness about API key security
- Contributing to community safety

❌ **Inappropriate Uses:**
- Collecting leaked keys for any purpose
- Accessing systems without authorization
- Public shaming or embarrassment
- Competitive intelligence gathering
- Any malicious activity

## Legal Compliance

### GitHub's Terms of Service
This tool complies with GitHub's:
- Acceptable Use Policy
- API Terms of Service
- Community Guidelines
- Coordinated Disclosure Policy

### Computer Fraud and Abuse Act (CFAA)
This tool:
- Only accesses public information
- Does not bypass any access controls
- Does not exceed authorized access
- Does not cause damage to systems

### GDPR & Privacy Laws
This tool:
- Does not collect personal data
- Does not store sensitive information
- Processes only public repository data
- Respects data minimization principles

## Responsible Disclosure Process

### Step 1: Discovery
When you find a potential leak:
1. Verify it appears to be a real key (not an example)
2. Check if the repository is active
3. Determine the severity

### Step 2: Reporting
1. Use GitHub's private vulnerability reporting
2. Use the generated report template
3. Be clear and specific about the issue
4. Provide actionable remediation steps

### Step 3: Follow-Up
1. Wait 48-72 hours for initial response
2. Be available to answer questions
3. Offer help if needed
4. Respect the maintainer's timeline

### Step 4: Disclosure
1. **Never** publicly disclose until fixed
2. If no response after 90 days, consider escalation
3. Coordinate with maintainer on disclosure timing
4. Give credit appropriately

## What to Do If...

### You Find a Critical Leak (e.g., production database)
1. Report immediately using private channels
2. Mark as "Critical" severity
3. Suggest immediate key revocation
4. Offer to help if needed
5. Follow up within 24 hours if no response

### The Maintainer Doesn't Respond
1. Wait at least 7 days
2. Try alternative contact methods (email, LinkedIn)
3. If still no response after 30 days, consider:
   - Contacting GitHub Support
   - Reporting to the service provider (e.g., Anthropic for Claude keys)
4. Document all attempts to contact

### The Maintainer Is Hostile or Dismissive
1. Remain professional and polite
2. Explain the risk clearly
3. Provide evidence if needed
4. If they refuse to act, document and move on
5. You've done your part

### You Accidentally Use a Leaked Key
1. **Stop immediately**
2. Report to the key owner
3. Report to the service provider
4. Document what happened
5. Learn from the mistake

## Red Lines (Never Cross These)

🚫 **Never:**
- Use leaked keys to access systems
- Share keys with anyone
- Create public lists of leaks
- Automate mass reporting
- Demand payment for disclosure
- Threaten public disclosure
- Access private repositories
- Bypass security controls
- Store keys in any form
- Use keys for testing

## Positive Examples

✅ **Good Behavior:**
- "I found an exposed API key in your repo. Here's how to fix it."
- Waiting patiently for maintainer response
- Offering to help with remediation
- Keeping the issue confidential
- Following up professionally

❌ **Bad Behavior:**
- "Your security is terrible, I found your key"
- Posting about the leak on social media
- Demanding credit or payment
- Testing if the key works
- Sharing the leak with others

## Community Standards

### As a User of This Tool
You agree to:
- Follow all ethical guidelines
- Use the tool responsibly
- Report misuse you observe
- Help improve the tool
- Support the community

### As a Contributor
You agree to:
- Maintain security standards
- Never introduce key logging
- Follow responsible disclosure
- Review code for safety
- Uphold ethical principles

## Reporting Misuse

If you observe misuse of this tool:
1. Document the misuse
2. Report to the repository maintainers
3. Report to GitHub if severe
4. Do not engage with the bad actor

## Educational Resources

Learn more about responsible disclosure:
- [HackerOne Disclosure Guidelines](https://www.hackerone.com/disclosure-guidelines)
- [CERT Guide to Coordinated Vulnerability Disclosure](https://vuls.cert.org/confluence/display/CVD)
- [GitHub Security Lab](https://securitylab.github.com/)
- [OWASP Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html)

## Questions About Ethics?

If you're unsure whether something is ethical:
1. Ask yourself: "Would I want someone to do this to me?"
2. Consider: "Could this cause harm?"
3. Check: "Is this legal?"
4. When in doubt, ask the community

Open an issue with the `ethics` label to discuss ethical questions.

## Conclusion

Security research is a privilege and a responsibility. By using this tool, you're joining a community dedicated to making the internet safer for everyone.

**Remember:**
- Be kind
- Be responsible  
- Be professional
- Be helpful

Together, we can build a more secure developer community. 🛡️

---

*This document is a living guide. Suggestions for improvement are welcome.*
