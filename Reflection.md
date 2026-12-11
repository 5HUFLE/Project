# Project Reflection: Building and Deploying FanBlock

## Development Approach and Major Technical Decisions

When I started building FanBlock, I wanted to keep the process manageable by working incrementally, i.e. start and finish one app/model first before moving to the other one, instead of trying to build everything all at once. I chose the Django tech stack because that is what we studied in class (and its the tech stack I am most comfortable in), so it made sense to stick with a framework I was already learning and build on top of it. For local development, I ran the project using Docker Compose with two containers, one for Django and one for PostgreSQL, which kept my local setup consistent and easy to rebuild whenever I changed dependencies or settings.

One of my early technical decisions was choosing PostgreSQL instead of sticking with Django's default SQLite database. PostgreSQL is simply a better decision for a real web application because it handles multiple users cleanly and works directly with cloud hosting platforms like Render, which made it easier when moving from local development to production.

A big part of my learning experience on this project was picking up Django features on my own that we did not cover in class. The main one was Django Forms. Learning how to use Django Forms made it much easier to connect user input directly to my models, handle server-side validation, and include CSRF protection automatically. I also learned how to use built-in features like the `@login_required` decorator and role checks to build a safer application and stop unauthenticated visitors from accessing protected pages.



## Changes from Milestone 1

Not much changed from Milestone 1 in terms of the core goals and structure of the project. The main shift in my approach was deciding to focus on functionality rather than aesthetics or how the pages look. Instead of spending a lot of time on styling and visual components, I put my effort into making sure the core features for accounts, venues, watch-party events, RSVPs, and moderation actually worked properly.



## Security Considerations and Implemented Safeguards

One thing that helped a lot was being able to apply what I learned from another course on the principles of secure system design right from the start of the project. Instead of developing a minimum viable product first and trying to add a security layer later, I built security into the app from the beginning. That approach actually made the project much easier to work on, because I did not have to go back and rewrite broken logic at the end or worry about missing some security features that I saved for later.

The misuser stories I wrote early on also helped me a lot in figuring out which security implementations needed to be added to the project. Having clear examples of how someone might try to abuse the site made it obvious where I needed access controls and validation. Throughout development, I manually tested all the user roles and their access levels to make sure I could prevent those misuser stories.

On the technical side, I implemented several safeguards across the code and deployment:

* **Access Controls and Input Validation:** I used `@login_required`, role checks, Django Forms for server-side validation, and Argon2 for password hashing. 
* **Production Configuration:** I kept my `.env` file out of GitHub so credentials stayed private, generated a new `DJANGO_SECRET_KEY` for Render, set `DJANGO_DEBUG=False` so error tracebacks are never exposed to users, and restricted `DJANGO_ALLOWED_HOSTS` to my `.onrender.com` domain.


Being able to build a full web application from scratch also gave me a perspective that directly connects to my career goals. I intend to pursue a career in offensive security, and most of the time, the website is what allows an attacker to get an initial foothold on a server. Going through the development process myself allowed me to see the subtle gaps developers might miss when they are creating an app, such as forgetting `@login_required` on a single view, leaving `DEBUG=True` in production, or misconfiguring role checks. Seeing how those mistakes happen from the developer's side is definitely going to be useful when I am looking for them from an offensive perspective.

## Testing Approach and Important Findings

I did not do any automated tests for this project. Instead, I tested everything manually by creating different user accounts (regular users, venue owners, admins, and a suspended user) and walking through the functionality as each of them. My workflow was to test each model and app as I developed them and only push to GitHub once I was satisfied that they worked.

Testing incrementally like this made it much easier to catch bugs early because I always knew which recent change caused an issue. After deploying to Render, I also did a final round of manual testing in an incognito browser window so I could verify HTTPS logins, form submissions, and suspended-user blocking without logging myself out of my admin session.

## Challenges, Solutions, Lessons Learned, and Remaining Limitations

The most memorable bug I ran into during deployment was a capitalization mismatch. On my Mac, the Django folder was named `FanBlock` with a capital `B`, and because macOS is case-insensitive, commands using `Fanblock` worked fine locally. As soon as I deployed to Render, which runs on Linux, the build failed with a `No such file or directory` error on `Fanblock/manage.py`. Checking the exact path tracked by Git and updating my Render commands to `FanBlock` fixed it right away. It was a good lesson that local environments can hide OS-level issues until you deploy.

Another small challenge was handling the initial demo data without breaking future deployments. Running `loaddata` in the Render build command worked well on the first deploy, but leaving it there would cause errors or overwrite live changes on future pushes, so I removed it right after verifying the live site. When writing the Docker installation guide for my `README.md`, I also realized someone cloning the repo could not just run `docker compose up` without a `.env` file, so I included the exact `.env` format in the README without exposing any real values.

There are still a few remaining limitations I would like to address in the future:

* **Visual Design:** Because I focused on functionality over aesthetics, the site still needs work to make it look good and feel more polished.
* **Venue Image Uploads:** Right now, venue owners only fill out text description boxes. Allowing them to upload actual images of their venues would make the site more engaging and would also make it much easier to verify venue details.


Overall, building and deploying FanBlock hands-on has been a fruitful experience. Designing with security in mind from the start, learning forms and access controls on my own, and working through real deployment issues gave me a much better understanding of how web applications work and where they are vulnurable, which will which will directly help me as I pursue a career in offensive security.