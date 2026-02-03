<h1>RP2040 Macro Keyboard (4-Key USB HID)</h1>

<h2>Overview</h2>
<p>
This project is a custom-built 4-key macro keyboard designed using the RP2040 microcontroller.
Each physical key sends a predefined keyboard input to a connected computer using USB HID
(Human Interface Device) standards. The device behaves like a standard USB keyboard and does
not require any additional drivers.
</p>

<h2>What I Made</h2>
<p>
I designed and built a macro keyboard consisting of:
</p>
<ul>
  <li>An RP2040-based microcontroller (XIAO RP2040)</li>
  <li>Four push buttons connected as input keys</li>
  <li>SK6812 addressable RGB LEDs for visual feedback</li>
  <li>Custom firmware written in CircuitPython</li>
</ul>

<p>
Each of the four keys is programmed to type a number from <strong>1 to 4</strong> when pressed.
The firmware uses edge detection to ensure that a key press is registered only once per press,
preventing repeated or unintended inputs.
</p>

<h2>Why I Made This Project</h2>
<p>
The purpose of this project was to understand how hardware and software interact in embedded
systems. Instead of using prebuilt solutions, I implemented the logic myself to gain a deeper
understanding of:
</p>
<ul>
  <li>Microcontroller GPIO input handling</li>
  <li>Internal pull-up resistors and active-low buttons</li>
  <li>USB HID communication</li>
  <li>Debouncing and state-based input detection</li>
  <li>Firmware structure using CircuitPython</li>
</ul>
<img width="1060" height="1435" alt="17270" src="https://github.com/user-attachments/assets/b40fbd43-9d17-44ed-b60c-00741932ba5e" />
<img width="1431" height="1271" alt="74900" src="https://github.com/user-attachments/assets/c9f51913-cc17-4732-82e7-f9c7f3880a80" />
<img width="1881" height="1309" alt="6251" src="https://github.com/user-attachments/assets/5dbacd62-c966-47c3-9817-6d547e4a33b4" />

<p>
This project also explores concepts used in professional keyboard firmware such as QMK,
including key mapping and software-controlled behavior, but implemented manually for learning
purposes.
</p>

<h2>How It Works</h2>
<p>
Each button is connected to a GPIO pin and configured using an internal pull-up resistor.
When a button is pressed, the signal transitions from HIGH to LOW. The firmware continuously
monitors the state of each button and detects a press using edge detection logic.
</p>

<p>
When a press is detected, the firmware sends the corresponding HID keycode (numbers 1 to 4)
over USB, making the device behave like a standard keyboard.
</p>

<h2>Firmware Details</h2>
<ul>
  <li>Programming language: CircuitPython</li>
  <li>Communication: USB HID Keyboard</li>
  <li>Debouncing: Software delay with state tracking</li>
  <li>Input mode: Active-low with internal pull-ups</li>
</ul>

<h2>What I Will Do With It</h2>
<p>
This macro keyboard can be expanded and adapted for many practical uses, such as:
</p>
<ul>
  <li>Custom shortcuts for productivity software</li>
  <li>Gaming macros</li>
  <li>Media control keys</li>
  <li>Layer-based key mappings similar to QMK</li>
  <li>Educational demonstrations of embedded systems</li>
</ul>

<p>
In the future, I plan to add features such as multi-layer key mapping, long-press detection,
and RGB-based status indicators to enhance usability and functionality.
</p>

<h2>Conclusion</h2>
<p>
This project demonstrates a complete embedded system workflow, from schematic design to
firmware development. It shows how a simple set of components can be transformed into a
fully functional USB device through careful hardware design and structured software logic.
</p>
