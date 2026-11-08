function fish_prompt
    set -l grad_light a87cb0  
    set -l grad_medium c29ac7    # Sakura pink
    set -l grad_dark   1a1726   # Background
    set -l grad_accent f0e2e8   # Sakura pink prompt symbol
    set -l dark_bg     1a1726  # Background
    set -l light_text  f0e2e8     # Pale pink
    set -l cyan        8bb3b3   # Sky blue
    set -l blue        7e9cd8  # Sky blue
    set -l green       9bb88b   # Matcha
    set -l ice         e6c79a  # Gold
    set -l srn_color   0C0709  # Dark text

    set -l git_info ""
    if git rev-parse --is-inside-work-tree >/dev/null 2>&1
        set -l branch (git symbolic-ref --short HEAD 2>/dev/null || echo 'detached')
        set -l dirty (git status --porcelain | head -c1 | string trim)
        set -l git_symbol ""
        
        if test -n "$dirty"
            set git_info "$git_symbol $branch ✱"
        else
            set git_info "$git_symbol $branch"
        end
    end

    # Directory: plum background, dark text
    set_color $grad_light
    printf ''
    set_color -b $grad_light $srn_color --bold
    printf (prompt_pwd | string replace $HOME '~')

    # SRN: sakura pink background, dark text
    set_color -b $grad_medium $grad_light
    printf ''
    set_color -b $grad_medium $srn_color --bold
    printf '  %s' PES2UG24CS157
    
    # Git branch: dark background, pale pink text
    if test -n "$git_info"
        set_color -b $dark_bg $grad_medium
        printf ''
        set_color -b $dark_bg $light_text
        printf ' %s ' "$git_info"
    end
    
    # Ending separator: plum
    if test -n "$git_info"
        set_color -b $grad_light $dark_bg
    else
        set_color -b $grad_light $grad_medium
    end
    printf ''

    set_color -b normal $grad_light
    printf '\n'
    
    # Second line
    set_color $grad_accent --bold
    printf ' '
    
    if test $status -ne 0
        set_color E63946 --bold
        printf '[%d] ' $status
    end
    
    set_color $grad_accent --bold
    printf ''
    set_color normal
end

function fish_right_prompt
    if set -q SSH_TTY
        set_color B565A7
        printf '%s@%s' (whoami) (hostname -s)
    end
    
    if set -q VIRTUAL_ENV
        set_color 9BD770
        printf '  '
        basename $VIRTUAL_ENV
    end
    
    set_color normal
end

function fish_title
    echo "✩‧₊˚"
end

set -gx LS_COLORS "di=38;5;218:ln=38;5;153:ex=38;5;203:*.fish=38;5;218:*.py=38;5;117:*.js=38;5;218:*.json=38;5;221:*.md=38;5;176:*.sh=38;5;149:*.txt=38;5;145:*.zip=38;5;203:*.tar=38;5;203:*.gz=38;5;203"

set -l pid $last_pid
sleep 0.5
kill $pid 2>/dev/null

alias colortest='show_gradient'

set -gx SPARK_HOME /opt/spark
set -gx PATH $PATH $SPARK_HOME/bin $SPARK_HOME/sbin
set -gx PYSPARK_PYTHON /usr/bin/python3
set -gx PYTHONPATH $SPARK_HOME/python $SPARK_HOME/python/lib/py4j-*.zip $SPARK_HOME/python/lib/pyspark.zip $PYTHONPATH
set -gx PYENV_ROOT $HOME/.pyenv
fish_add_path $PYENV_ROOT/bin
set -gx PYENV_ROOT $HOME/.pyenv
fish_add_path $PYENV_ROOT/bin
fish_add_path $PYENV_ROOT/shims

set -gx SPARK_HOME /opt/spark
fish_add_path $SPARK_HOME/bin
fish_add_path $SPARK_HOME/sbin

set -gx PYSPARK_PYTHON python3

