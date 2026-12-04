use framework "AppKit"
use scripting additions

-- Search only the launched app's window. Candidate titles have a rank prefix
-- which distinguishes a rendered result from the input field or an example.
on waitForElement(hostPID, wantedRole, expectedLabels)
    set deadline to (current date) + 150
    set seen to {}
    repeat
        tell application "System Events"
            set hostProcess to a reference to (first application process whose unix id is hostPID)
            if (exists hostProcess) and (exists window 1 of hostProcess) then
                set elements to entire contents of window 1 of hostProcess
                set seen to {}
                repeat with elementRef in elements
                    try
                        set uiElement to contents of elementRef
                        if role of uiElement is wantedRole then
                            repeat with attributeName in {"AXTitle", "AXDescription", "AXValue"}
                                if exists attribute (contents of attributeName) of uiElement then
                                    set labelText to value of attribute (contents of attributeName) of uiElement
                                    if class of labelText is text and labelText is not "" then
                                        considering case and diacriticals
                                            if labelText is in expectedLabels then return uiElement
                                        end considering
                                        if (count of seen) < 16 then set end of seen to labelText
                                    end if
                                end if
                            end repeat
                        end if
                    end try
                end repeat
            end if
        end tell
        if (current date) ≥ deadline then error "Missing " & wantedRole & " " & item 1 of expectedLabels & ". Visible labels: " & (seen as text)
        delay 0.5
    end repeat
end waitForElement

on pressButton(hostPID, labels)
    set buttonRef to my waitForElement(hostPID, "AXButton", labels)
    tell application "System Events" to perform action "AXPress" of buttonRef
end pressButton

on run argv
    set hostPID to (item 1 of argv) as integer
    my pressButton(hostPID, {"The king speaks."})
    set hostApp to current application's NSRunningApplication's runningApplicationWithProcessIdentifier:hostPID
    -- CPU_TYPE_ARM64 from mach/machine.h.
    if (hostApp's executableArchitecture() as integer) is not 16777228 then error "Desktop app process did not run as arm64"
    log "Quenya Translator.app is running natively as arm64"
    my waitForElement(hostPID, "AXStaticText", {"[1] i aran quetë"})
    log "App window: The king speaks. -> i aran quetë"
    my pressButton(hostPID, {"⇄ Swap", "Swap direction"})
    my pressButton(hostPID, {"Translate ⌘↵"})
    my waitForElement(hostPID, "AXStaticText", {"[1] The king speaks."})
    log "App window: i aran quetë -> The king speaks."
end run
